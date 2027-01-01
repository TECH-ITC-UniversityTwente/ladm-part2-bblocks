#!/usr/bin/env bash
# Round-trip test of the PostGIS example.
#
# Loads the agency schemas and the baseline, applies the five events of the Tellaria scenario, exports each
# agency's feature collection after every step, and compares the exports with scenario/tellaria/snapshots.
# Also checks that no reference dangles and that two versions of one object cannot overlap in time.
#
# Connection: the standard PostgreSQL variables (PGHOST, PGPORT, PGUSER, PGPASSWORD). The test creates and
# drops its own database (LADM_TEST_DB, default ladm_test).
#   bash implementation/postgis/test/run.sh           # on PostgreSQL with PostGIS
#   bash implementation/postgis/test/run.sh --shim    # on plain PostgreSQL: geometry kept as GeoJSON text
set -euo pipefail
export PGOPTIONS="${PGOPTIONS:-} -c client_min_messages=warning"
HERE=$(cd "$(dirname "$0")" && pwd)
PG=$(dirname "$HERE")
ROOT=$(cd "$PG/../.." && pwd)
SHIM=0; [ "${1:-}" = "--shim" ] && SHIM=1
DB=${LADM_TEST_DB:-ladm_test}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

psql -X -q -v ON_ERROR_STOP=1 -d postgres -c "DROP DATABASE IF EXISTS $DB" -c "CREATE DATABASE $DB"
P="psql -X -q -v ON_ERROR_STOP=1 -d $DB"

if [ "$SHIM" = 1 ]; then
  echo "Running with the GeoJSON stand-in, not PostGIS"
  $P -f "$HERE/postgis-shim.sql"
  sed '/CREATE EXTENSION IF NOT EXISTS postgis/d' "$PG/sql/00-extensions.sql" | $P
else
  $P -f "$PG/sql/00-extensions.sql"
  echo "PostGIS $($P -At -c 'SELECT postgis_lib_version()') on $($P -At -c 'SHOW server_version')"
fi
$P -f "$PG/sql/01-codelists.sql"
for s in 02-registry 03-cadastre 04-municipality; do
  if [ "$SHIM" = 1 ]; then
    sed -e 's/geometry(Polygon, 25832)/jsonb/' -e '/USING gist (geom)/d' "$PG/sql/$s.sql" | $P
  else
    $P -f "$PG/sql/$s.sql"
  fi
done
$P -f "$PG/sql/05-baseline.sql"

export_snapshot() {
  for s in registry cadastre municipality; do $P -At -c "SELECT $s.collection()" > "$WORK/$1-$s.json"; done
}
export_snapshot baseline
for e in E1 E2 E3 E4 E5; do
  $P -f "$PG/sql/events/$e.sql"
  export_snapshot "after-$e"
done

FAIL=0
DANGLING=$($P -At -c "SELECT count(*) FROM (SELECT * FROM registry.dangling_reference
  UNION ALL SELECT * FROM cadastre.dangling_reference UNION ALL SELECT * FROM municipality.dangling_reference) d")
echo "Dangling references: $DANGLING"
[ "$DANGLING" = 0 ] || FAIL=1

# A second open version of R-0002 overlaps the current one and must be refused by the exclusion constraint.
if $P -c "INSERT INTO registry.rrr (id, version, feature_type, rid_ns, rid_local, rrr_type, party, unit, sources,
          begin_lifespan, begin_event)
          SELECT id, 2, feature_type, rid_ns, rid_local, rrr_type, party, unit, sources, '2027-12-01', begin_event
          FROM registry.rrr WHERE id LIKE '%R-0002'" 2>/dev/null; then
  echo "Overlapping version: NOT refused"; FAIL=1
else
  echo "Overlapping version: refused"
fi

python3 "$HERE/compare.py" "$ROOT/scenario/tellaria/snapshots" "$WORK" || FAIL=1
psql -X -q -d postgres -c "DROP DATABASE IF EXISTS $DB"
exit $FAIL
