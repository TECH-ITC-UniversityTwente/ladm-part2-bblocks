"""Round-trip test of the file geodatabase example.

For each agency of the Tellaria scenario (Registry, Cadastre, Municipality) it creates a file geodatabase, loads
the agency's baseline, and records the events by applying the agency's change sets in order, as its own
system would. After every step it exports the agency's data as block JSON and compares it with
scenario/tellaria/snapshots, version by version. It also checks that no reference inside an agency dangles, that
every current BAUnit has a current RRR, and that a second version overlapping an existing one is refused. Exit code 0 when everything holds, 1 otherwise.

    python implementation/filegdb/run.py                      # file geodatabases, with GDAL 3.6 or later
    python implementation/filegdb/run.py --out gdb            # keep the .gdb folders in ./gdb, to open in ArcGIS Pro or QGIS
    python implementation/filegdb/run.py --store standin      # without GDAL: SQLite imitating a geodatabase

A file geodatabase has no constraint that stops two versions of one object from overlapping in time, as the
exclusion constraint of the PostGIS example does. Here the loader enforces the rule; in ArcGIS it would be an
attribute rule or the service in front of the geodatabase.
"""
import argparse, collections, glob, json, pathlib, re, shutil, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "implementation" / "postgis" / "test"))
import mapping as M          # noqa: E402
import store as S            # noqa: E402
import compare               # noqa: E402

SCENARIO = ROOT / "scenario" / "tellaria"
STEWARDS = ["registry", "cadastre", "municipality"]
EVENTS = sorted((d.name for d in (SCENARIO / "events").iterdir() if d.is_dir()), key=lambda n: int(n[1:]))


class Refused(Exception):
    pass


# ------------------------------------------------------------------ code lists -> coded-value domains
def codelists():
    """Code list name -> {concept URI: English label}, from the register's Turtle (generic and Tellaria)."""
    files = sorted(glob.glob(str(ROOT / "def" / "codelist" / "*.ttl")))
    files += [str(ROOT / "_sources" / "profiles" / "tellaria" / "codelists" / "data.ttl")]
    out = collections.defaultdict(dict)
    for f in files:
        text = pathlib.Path(f).read_text(encoding="utf-8")
        for block in re.split(r"\s\.\s*\n", text):
            m = re.search(r"<([^>]+)>\s+a\s+skos:Concept", block)
            s = re.search(r"skos:inScheme\s+<([^>]+)>", block)
            if not (m and s):
                continue
            lab = re.search(r'skos:prefLabel\s+(?:"[^"]*"@\w+\s*,\s*)*"([^"]*)"@en', block)
            out[s.group(1).rstrip("/").split("/")[-1]][m.group(1)] = lab.group(1) if lab else m.group(1)
    return dict(out)


# ------------------------------------------------------------------ one agency's geodatabase
class Agency:
    def __init__(self, store, domains):
        self.s = store
        self.domains = domains
        self.outside = []                                          # code values not in their domain
        self.index = collections.defaultdict(lambda: collections.defaultdict(list))   # table -> URI -> versions
        self.kids = {}                                             # version URI -> {related table: rows}
        self.children = M.child_tables()
        self.relations = 0
        dof = M.domains_of_fields()
        self.s.add_domains(domains)
        self.dof = dof
        for t, geom in M.TABLES.items():
            self.s.create_table(t, M.table_fields(t), geom, {c: dof[(t, c)] for (tt, c) in dof if tt == t})
        for t, (parent, fields) in self.children.items():
            self.s.create_table(t, fields, False, {c: dof[(t, c)] for (tt, c) in dof if tt == t})
        for t, (parent, _) in self.children.items():
            self.relations += self.s.relate(parent, t)

    def versions(self, table, uri):
        """The versions recorded so far, from the loader's own index: the geodatabase is not read while writing."""
        return sorted(self.index[table][uri], key=lambda r: r["version"])

    def apply(self, feature):
        """Record one feature of a change set: a new object, a new version, or an existing version ended."""
        table = M.FEATURE_TYPES[feature["featureType"]]["table"]
        existing = self.versions(table, feature["id"])
        props = feature.get("properties") or {}
        begin = props.get("beginLifespanVersion")
        n = int(feature["versionId"].rsplit("/", 1)[1]) if "versionId" in feature else None   # the version it states
        if table not in M.VERSIONED_TABLES:
            same = existing
        elif n is not None:
            same = [r for r in existing if r["version"] == n]
        else:
            same = [r for r in existing if r.get("begin_lifespan") == begin]
        if same:                                                   # the same version: update it (usually its end)
            t, row, geom, kids = M.to_rows(feature, same[-1]["version"])
            if kids != self._children_of(row["version_uri"]) or (geom is not None and not M.TABLES[t]):
                raise Refused(f"{feature['id']}: lists of a recorded version cannot change; record a new version")
            changes = {c: row.get(c) for c, _ in M.table_fields(t) if c not in ("object_uri", "version", "version_uri")
                       and row.get(c) != same[-1].get(c)}
            if changes:
                self.s.update(t, row["version_uri"], changes)
                same[-1].update(changes)
            return
        if table in M.VERSIONED_TABLES and existing:               # a new version: it may not overlap another
            end = props.get("endLifespanVersion")
            for r in existing:
                if overlaps(begin, end, r.get("begin_lifespan"), r.get("end_lifespan")):
                    raise Refused(f"{feature['id']}: new version overlaps version {r['version']}")
        version = (existing[-1]["version"] + 1) if existing else 1
        if n is not None and n != version:
            raise Refused(f"{feature['id']}: version {n} given, but the next version is {version}")
        t, row, geom, kids = M.to_rows(feature, version)
        self._check_codes(t, row)
        for ct, rows in kids.items():
            for r in rows:
                self._check_codes(ct, r)
        self.s.insert(t, row, geom)
        self.index[t][row["object_uri"]].append(dict(row))
        for ct, rows in kids.items():
            for r in rows:
                self.s.insert(ct, r)
        self.kids[row["version_uri"]] = kids

    def _check_codes(self, table, row):
        for col, v in row.items():
            cl = self.dof.get((table, col))
            if cl and v not in self.domains.get(cl, {}):
                self.outside.append(f"{table}.{col} = {v}")

    def _children_of(self, vuri):
        return self.kids.get(vuri, {})

    def export(self):
        """The agency's data as a feature collection: every version of every object, ended versions included."""
        kids = collections.defaultdict(lambda: collections.defaultdict(list))
        for ct in self.children:
            for r, _ in self.s.rows(ct):
                kids[r["parent"]][ct].append(r)
        feats = []
        for t in M.TABLES:
            for r, g in sorted(self.s.rows(t), key=lambda rg: (rg[0]["object_uri"], rg[0]["version"])):
                feats.append(M.from_rows(r, normalise(g), kids[r["version_uri"]]))
        return {"type": "FeatureCollection", "features": feats}


def overlaps(b1, e1, b2, e2):
    far = "9999-12-31T23:59:59Z"
    return b1 < (e2 or far) and b2 < (e1 or far)


def normalise(g):
    """Geometry as the blocks have it: a polygon (not a one-part multipolygon), exterior ring counter-clockwise
    (GeoJSON, RFC 7946) rather than clockwise (ESRI), coordinates rounded to the geodatabase's 0.1 mm grid."""
    if g is None:
        return None
    if g["type"] == "MultiPolygon" and len(g["coordinates"]) == 1:
        g = {"type": "Polygon", "coordinates": g["coordinates"][0]}
    def num(x):
        x = round(x, 4)
        return int(x) if float(x).is_integer() else x
    def orient(ring, outer):
        a = sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1] for i in range(len(ring) - 1))
        return list(reversed(ring)) if (a < 0) == outer else ring
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    polys = [[orient([[num(x) for x in c] for c in r], i == 0) for i, r in enumerate(p)] for p in polys]
    return {"type": g["type"], "coordinates": polys[0] if g["type"] == "Polygon" else polys}


def load(path):
    p = pathlib.Path(path)
    return json.loads(p.read_text(encoding="utf-8"))["features"] if p.exists() else []


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--store", choices=["gdal", "standin"], default="gdal")
    ap.add_argument("--out", help="folder for the .gdb files (kept); default: a temporary folder, removed afterwards")
    a = ap.parse_args()

    out = pathlib.Path(a.out) if a.out else pathlib.Path(tempfile.mkdtemp())
    out.mkdir(parents=True, exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp())
    domains = codelists()
    agencies = {}
    for st in STEWARDS:
        if a.store == "gdal":
            gdb = out / f"{st}.gdb"
            if gdb.exists():
                shutil.rmtree(gdb)
            store = S.GdalStore(gdb)
        else:
            store = S.StandInStore()
        agencies[st] = Agency(store, domains)
    first = agencies[STEWARDS[0]].s
    print(f"Store: {first.name}" + (f", GDAL {first.version}" if a.store == "gdal" else ""))
    print(f"Coded-value domains: {len(domains)} code lists; related tables: {len(agencies[STEWARDS[0]].children)}, "
          f"as relationship classes: {agencies[STEWARDS[0]].relations}")

    ok = True
    for st, ag in agencies.items():
        for f in load(SCENARIO / "snapshots" / "baseline" / f"{st}.json"):
            ag.apply(f)
        ag.s.commit()
        (work / f"baseline-{st}.json").write_text(json.dumps(ag.export()), encoding="utf-8")
    for e in EVENTS:
        for st, ag in agencies.items():
            for f in load(SCENARIO / "events" / e / f"{st}.json"):
                ag.apply(f)
            ag.s.commit()
            (work / f"after-{e}-{st}.json").write_text(json.dumps(ag.export()), encoding="utf-8")

    dangling = 0
    for st, ag in agencies.items():
        feats = ag.export()["features"]
        own = {f["id"] for f in feats}
        hosts = {f["id"].split("/")[2] for f in feats}
        for f in feats:
            for ref in M.references(f):
                base = re.sub(r"/v/[0-9]+$", "", ref)
                if base.split("/")[2] in hosts and base not in own:
                    dangling += 1
                    print(f"  dangling in {st}: {f['id']} -> {ref}")
    print(f"Dangling references: {dangling}")
    outside = [x for ag in agencies.values() for x in ag.outside]
    for x in outside:
        print(f"  outside its domain: {x}")
    print(f"Code values outside their coded-value domain: {len(outside)}")
    ok &= not outside
    ok &= dangling == 0

    # ISO 19152-1: a BAUnit has 1..* RRRs. The RRR holds the reference, so this is checked on the agency's data.
    lonely = []
    for st, ag in agencies.items():
        feats = [f for f in ag.export()["features"] if "endLifespanVersion" not in f["properties"]]
        units = {f["properties"].get("unit") for f in feats if M.FEATURE_TYPES[f["featureType"]]["table"] == "rrr"}
        lonely += [f["versionId"] for f in feats if f["featureType"] == "LA_BAUnit" and f["id"] not in units]
    for x in lonely:
        print(f"  without a current RRR: {x}")
    print(f"Current BAUnits without a current RRR: {len(lonely)}")
    ok &= not lonely

    reg = agencies["registry"]
    r2 = next(f for f in reg.export()["features"] if f["id"].endswith("/rrr/R-0002"))
    second = json.loads(json.dumps(r2))
    second["versionId"] = r2["id"] + "/v/2"
    second["properties"]["beginLifespanVersion"] = "2027-12-01T00:00:00Z"
    try:
        reg.apply(second)
        print("Overlapping version: NOT refused")
        ok = False
    except Refused:
        print("Overlapping version: refused by the loader (a file geodatabase has no such constraint)")

    ok &= compare.compare(SCENARIO / "snapshots", work)
    for ag in agencies.values():
        ag.s.close()
    shutil.rmtree(work, ignore_errors=True)
    if a.store == "gdal":
        if a.out:
            print(f"Geodatabases kept in {out.resolve()}")
        else:
            shutil.rmtree(out, ignore_errors=True)
    print("PASSED" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
