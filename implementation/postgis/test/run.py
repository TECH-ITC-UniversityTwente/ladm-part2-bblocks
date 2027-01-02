"""Round-trip test of the PostGIS example, on any system with Python 3 and psql (Windows, macOS, Linux).

Loads the agency schemas and the baseline into a new database, applies the events of the Tellaria scenario,
exports each agency's feature collection after every step, and compares the exports with
scenario/tellaria/snapshots. Also checks that no reference dangles, that every current BAUnit has a current RRR,
and that two versions of one object cannot overlap in time. Exit code 0 when everything holds, 1 otherwise.

    python implementation/postgis/test/run.py                  # PostgreSQL with PostGIS
    python implementation/postgis/test/run.py --shim           # plain PostgreSQL, geometry kept as GeoJSON
    python implementation/postgis/test/run.py --keep           # keep the database afterwards, to look around

Connection: --host, --port, --user, or the standard variables PGHOST, PGPORT, PGUSER, PGPASSWORD. Without a
password in PGPASSWORD (or a pgpass file) the script asks for it once. The test creates and drops its own
database (--db, default ladm_part2_bblocks); the user needs the right to create databases. It marks that
database with a comment and never drops a database of the same name that does not carry the mark.
psql is taken from PATH, or from the PostgreSQL installation folder on Windows, or from --psql.
"""
import argparse, getpass, glob, os, pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
PG = HERE.parent
ROOT = PG.parent.parent
sys.path.insert(0, str(HERE))
import compare  # noqa: E402

MARK = "Test database of the LADM Part 2 building blocks PostGIS example (implementation/postgis/test/run.py)"


def find_psql(given):
    if given:
        return given
    found = shutil.which("psql")
    if found:
        return found
    # Windows installer (EDB): C:\Program Files\PostgreSQL\<version>\bin\psql.exe, newest first
    cands = glob.glob(r"C:\Program Files\PostgreSQL\*\bin\psql.exe")
    cands.sort(key=lambda p: int(pathlib.Path(p).parent.parent.name.split(".")[0]) if
               pathlib.Path(p).parent.parent.name.split(".")[0].isdigit() else 0, reverse=True)
    if cands:
        return cands[0]
    sys.exit("psql not found: add PostgreSQL's bin folder to PATH, or pass --psql <path to psql>")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--shim", action="store_true", help="run on plain PostgreSQL without PostGIS")
    ap.add_argument("--keep", action="store_true", help="keep the test database afterwards")
    ap.add_argument("--db", default=os.environ.get("LADM_DB", "ladm_part2_bblocks"))
    ap.add_argument("--host"), ap.add_argument("--port"), ap.add_argument("--user"), ap.add_argument("--psql")
    a = ap.parse_args()

    env = dict(os.environ)
    for k, v in (("PGHOST", a.host), ("PGPORT", a.port), ("PGUSER", a.user)):
        if v:
            env[k] = v
    env["PGCLIENTENCODING"] = "UTF8"            # the SQL files and the exports are UTF-8, also on Windows
    env["PGOPTIONS"] = (env.get("PGOPTIONS", "") + " -c client_min_messages=warning").strip()
    psql = find_psql(a.psql)

    def run(db, sql=None, file=None, value=False, check=True):
        cmd = [psql, "-X", "-q", "-w", "-v", "ON_ERROR_STOP=1", "-d", db]   # -w: never prompt; the password comes from here
        if value:
            cmd += ["-A", "-t"]
        if file:
            cmd += ["-f", str(file)]
        elif sql is not None and not value:
            cmd += ["-f", "-"]
        if value:
            cmd += ["-c", sql]
            sql = None
        p = subprocess.run(cmd, input=(sql.encode("utf-8") if sql is not None else None), env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if check and p.returncode != 0:
            sys.stderr.write(p.stderr.decode("utf-8", "replace"))
            sys.exit(f"psql failed on {file.name if file else 'a statement'}")
        return p

    def drop(db):
        """Drop the test database, but only one this script created (it carries MARK as its comment)."""
        q = (f"SELECT coalesce(shobj_description(oid, 'pg_database'), '') FROM pg_database WHERE datname = '{db}'")
        found = run("postgres", value=True, sql=q).stdout.decode("utf-8").strip()
        if not found and run("postgres", value=True, sql=f"SELECT 1 FROM pg_database WHERE datname = '{db}'").stdout.strip() == b"":
            return                                   # does not exist
        if found != MARK:
            sys.exit(f"Database {db} exists and was not created by this test, so it is left alone. "
                     "Use --db to choose another name, or drop it yourself.")
        run("postgres", value=True, sql=f"DROP DATABASE {db}")

    # ask for the password once if psql would need one
    probe = run("postgres", value=True, sql="SELECT 1", check=False)
    if probe.returncode != 0 and b"password" in probe.stderr.lower() and "PGPASSWORD" not in env:
        env["PGPASSWORD"] = getpass.getpass("PostgreSQL password: ")
        probe = run("postgres", value=True, sql="SELECT 1", check=False)
    if probe.returncode != 0:
        sys.exit("Cannot connect: " + probe.stderr.decode("utf-8", "replace").strip())

    if not re.fullmatch(r"[a-z_][a-z0-9_]*", a.db):
        sys.exit("--db: use lower-case letters, digits and underscores only")
    drop(a.db)
    run("postgres", value=True, sql=f"CREATE DATABASE {a.db}")
    run("postgres", value=True, sql=f"COMMENT ON DATABASE {a.db} IS '{MARK}'")
    sqldir = PG / "sql"
    read = lambda name: (sqldir / name).read_text(encoding="utf-8")
    if a.shim:
        print("Running with the GeoJSON stand-in, not PostGIS")
        run(a.db, file=HERE / "postgis-shim.sql")
        run(a.db, sql=read("00-extensions.sql").replace("CREATE EXTENSION IF NOT EXISTS postgis;", ""))
    else:
        have = run(a.db, value=True, sql="SELECT count(*) FROM pg_available_extensions WHERE name = 'postgis'")
        if have.stdout.decode().strip() == "0":
            drop(a.db)
            sys.exit("PostGIS is not installed on this PostgreSQL server. Install it (on Windows: Stack Builder, "
                     "Spatial Extensions), or run with --shim to test without it.")
        run(a.db, file=sqldir / "00-extensions.sql")
        v = run(a.db, value=True, sql="SELECT postgis_lib_version() || ' on PostgreSQL ' || current_setting('server_version')")
        print("PostGIS " + v.stdout.decode().strip())
    run(a.db, file=sqldir / "01-codelists.sql")
    for s in ("02-registry.sql", "03-cadastre.sql", "04-municipality.sql"):
        if a.shim:
            text = "\n".join(l for l in read(s).replace("geometry(Polygon, 25832)", "jsonb").splitlines()
                             if "USING gist (geom)" not in l)
            run(a.db, sql=text)
        else:
            run(a.db, file=sqldir / s)
    run(a.db, file=sqldir / "05-baseline.sql")

    work = pathlib.Path(tempfile.mkdtemp())
    def export(snap):
        for st in ("registry", "cadastre", "municipality"):
            out = run(a.db, value=True, sql=f"SELECT {st}.collection()").stdout.decode("utf-8")
            (work / f"{snap}-{st}.json").write_text(out, encoding="utf-8")
    export("baseline")
    for ev in sorted((sqldir / "events").glob("E*.sql"), key=lambda f: int(f.stem[1:])):
        run(a.db, file=ev)
        export(f"after-{ev.stem}")

    ok = True
    n = run(a.db, value=True, sql="SELECT count(*) FROM (SELECT * FROM registry.dangling_reference UNION ALL "
            "SELECT * FROM cadastre.dangling_reference UNION ALL SELECT * FROM municipality.dangling_reference) d")
    n = n.stdout.decode().strip()
    print(f"Dangling references: {n}")
    ok &= n == "0"
    n = run(a.db, value=True, sql="SELECT count(*) FROM (SELECT * FROM registry.baunit_without_rrr UNION ALL "
            "SELECT * FROM cadastre.baunit_without_rrr UNION ALL SELECT * FROM municipality.baunit_without_rrr) b")
    n = n.stdout.decode().strip()
    print(f"Current BAUnits without a current RRR: {n}")
    ok &= n == "0"

    # A second open version of R-0002 overlaps the current one: the exclusion constraint must refuse it.
    p = run(a.db, check=False, sql=(
        "INSERT INTO registry.rrr (id, version, feature_type, rid_ns, rid_local, rrr_type, party, unit, sources, "
        "begin_lifespan, begin_event) SELECT id, 2, feature_type, rid_ns, rid_local, rrr_type, party, unit, "
        "sources, '2027-12-01', begin_event FROM registry.rrr WHERE id LIKE '%R-0002'"))
    refused = p.returncode != 0
    print("Overlapping version: " + ("refused" if refused else "NOT refused"))
    ok &= refused

    ok &= compare.compare(ROOT / "scenario" / "tellaria" / "snapshots", work)
    shutil.rmtree(work, ignore_errors=True)
    if a.keep:
        print(f"Database {a.db} kept")
    else:
        drop(a.db)
    print("PASSED" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
