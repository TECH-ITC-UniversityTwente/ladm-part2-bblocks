"""Data services for the Tellaria agencies, over the database of the PostGIS example, with a small app.

Three services, one per agency, each reading only its own schema and shaped like OGC API - Features:

    /registry/     parties, BAUnits, RRRs, administrative sources
    /cadastre/     spatial units, spatial sources
    /municipality/ zones, BAUnits and restrictions of public law, permits and decisions

Each has a landing page, /conformance, /collections, /collections/{c}, /collections/{c}/queryables,
/collections/{c}/items and /collections/{c}/items/{localId}, and /changes (the change events the agency announced).
The items are the features of the building blocks, exactly as the blocks define them. Query parameters:

    at=2027-06-01T00:00:00Z   the data as published at that moment: the versions valid then, without an end that
                              came later (default: the versions that have not ended)
    datetime=2020-01-01T00:00:00Z/..   every version whose lifespan overlaps the instant or interval (OGC API -
                              Features), ended versions included; '..' leaves an end open
    bbox=x1,y1,x2,y2          in EPSG:25832, the coordinate reference system of the data
    limit=, offset=           paging (default 100)
    {property}={URI or value} e.g. su=https://id.cadastre.tellaria.example/spatialunit/A-102: features whose
                              property equals the value or, for a list, contains it (a version URI matches too)

/resolve?uri=... returns the feature a Tellaria URI identifies; a version URI ({URI}/v/{n}) returns that version.
A BAUnit comes with a link to its RRRs (relation type part1:LA_BAUnit.rrr): the RRRs hold the reference to the
BAUnit, so the service publishes the other end of the association as a link, computed when asked.
It stands in for the .example domains, which do not resolve on the web. /app/ is the app.

    python implementation/services/server.py --user postgres          then open http://localhost:8000/app/

Needs Python 3 and psql; the database is the one that implementation/postgis/test/run.py --keep leaves behind.
Informative example, not part of ISO 19152; a development server, not for production.
"""
import argparse, getpass, json, os, pathlib, re, subprocess, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, urlencode

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "implementation" / "postgis" / "test"))
from run import find_psql  # noqa: E402   (the PostGIS test finds psql, also on Windows)

AGENCIES = {
    "registry": {"title": "Tellaria Land Registry", "host": "id.registry.tellaria.example"},
    "cadastre": {"title": "Tellaria Cadastre", "host": "id.cadastre.tellaria.example"},
    "municipality": {"title": "Municipality of Ashford", "host": "id.ashford.tellaria.example"},
}
COLLECTIONS = {
    "parties": ("Parties", ["LA_Party", "LA_GroupParty"]),
    "baunits": ("Basic administrative units", ["LA_BAUnit"]),
    "rrr": ("Rights, restrictions and responsibilities", ["LA_Right", "LA_Restriction", "LA_Mortgage", "LA_Responsibility"]),
    "sources": ("Sources", ["LA_AdministrativeSource", "LA_SpatialSource"]),
    "spatialunits": ("Spatial units", ["LA_SpatialUnit", "LA_LegalSpaceParcel", "LA_LegalSpaceBuildingUnit"]),
}
CONFORMANCE = ["http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/core",
               "http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/geojson",
               "http://www.opengis.net/spec/ogcapi-features-3/1.0/conf/queryables",
               "http://www.opengis.net/spec/ogcapi-features-3/1.0/conf/queryables-query-parameters",
               "http://www.opengis.net/spec/json-fg-1/0.2/conf/core"]
CRS = "http://www.opengis.net/def/crs/EPSG/0/25832"
REL_RRR = "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.rrr"
REL_QUERYABLES = "http://www.opengis.net/def/rel/ogc/1.0/queryables"
# The properties each collection can be filtered on ({property}={value}), published as queryables (OGC API -
# Features Part 3). References are what lets another agency find the objects that point to its own.
URI = {"type": "string", "format": "uri"}
QUERYABLES = {
    "parties": {"type": {**URI, "description": "LA_PartyType concept"},
                "unit": {**URI, "description": "A BAUnit that is itself the party (party type baunit)"}},
    "baunits": {"type": {**URI, "description": "LA_BAUnitType concept"},
                "su": {**URI, "description": "A spatial unit, held by the Cadastre or the Municipality: the BAUnits whose su lists it. "
                                             "With or without /v/{n}: a version URI matches the object, and the object matches every version."}},
    "rrr": {"type": {**URI, "description": "Concept of LA_RightType, LA_RestrictionType or LA_ResponsibilityType"},
            "unit": {**URI, "description": "A BAUnit: its rights, restrictions and responsibilities"},
            "party": {**URI, "description": "A party: its rights, restrictions and responsibilities"},
            "source": {**URI, "description": "An administrative source: the RRRs it records"},
            "right": {**URI, "description": "A right: the mortgages on it"}},
    "sources": {"type": {**URI, "description": "Concept of LA_AdministrativeSourceType or LA_SpatialSourceType"},
                "conveyancer": {**URI, "description": "A party: the sources it drew up"}},
    "spatialunits": {"label": {"type": "string", "description": "Label, such as A-102"},
                     "extAddressID": {**URI, "description": "An address of the Municipality"}},
}
TIME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})?)?$")
KEY_RE = re.compile(r"^[A-Za-z]{1,40}$")


class BadRequest(Exception):
    pass


class Database:
    """Runs SQL through psql; values reach SQL only as psql variables (:'name'), never by string formatting."""
    def __init__(self, db, psql, env):
        self.db, self.psql, self.env = db, psql, env

    def json(self, sql, **params):
        cmd = [self.psql, "-X", "-q", "-w", "-A", "-t", "-v", "ON_ERROR_STOP=1", "-d", self.db]   # -w: never prompt
        for k, v in params.items():
            cmd += ["-v", f"{k}={v}"]
        p = subprocess.run(cmd, input=sql.encode("utf-8"), env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if p.returncode != 0:
            raise RuntimeError(p.stderr.decode("utf-8", "replace").strip())
        out = p.stdout.decode("utf-8").strip()
        return json.loads(out) if out else None


def time_clause(at):
    """Versions valid at a moment, or those that have not ended. Sources are not versioned: they count from
    their recordation (or acceptance, or submission)."""
    begin = ("coalesce(f.feature->'properties'->>'beginLifespanVersion', f.feature->'properties'->>'recordation', "
             "f.feature->'properties'->>'acceptance', f.feature->'properties'->>'submission')")
    end = "f.feature->'properties'->>'endLifespanVersion'"
    if at is None:
        return f"{end} IS NULL"
    return f"({begin} IS NULL OR ({begin})::timestamptz <= :'at'::timestamptz) AND ({end} IS NULL OR ({end})::timestamptz > :'at'::timestamptz)"


def as_published(at):
    """With at=, a version that ended later is shown as the agency published it at that moment: without the end
    it did not have yet."""
    if at is None:
        return "f.feature"
    return ("CASE WHEN (f.feature->'properties'->>'endLifespanVersion')::timestamptz > :'at'::timestamptz "
            "THEN f.feature #- '{properties,endLifespanVersion}' #- '{properties,endEvent}' ELSE f.feature END")


def query_items(db, schema, types, q, local_id=None):
    """The features of one collection of one agency, filtered; -> (number matched, features)."""
    params = {"types": ",".join(types)}
    where = ["f.feature->>'featureType' = ANY(string_to_array(:'types', ','))"]
    at = q.pop("at", None)
    if at is not None:
        if not TIME_RE.match(at):
            raise BadRequest("at: use an ISO 8601 date or time, e.g. 2027-06-01T00:00:00Z")
        params["at"] = at
    dt = q.pop("datetime", None)
    if dt is not None:
        if at is not None:
            raise BadRequest("use at or datetime, not both")
        parts = dt.split("/")
        if len(parts) > 2 or not all(x == ".." or TIME_RE.match(x) for x in parts) or parts == ["..", ".."]:
            raise BadRequest("datetime: an ISO 8601 instant, or an interval start/end where '..' is open")
        begin = ("coalesce(f.feature->'properties'->>'beginLifespanVersion', f.feature->'properties'->>'recordation', "
                 "f.feature->'properties'->>'acceptance', f.feature->'properties'->>'submission')")
        end = "f.feature->'properties'->>'endLifespanVersion'"
        lo, hi = (parts[0], parts[0]) if len(parts) == 1 else parts
        # lifespans are half-open, [begin, end): an instant t needs begin <= t < end, an interval [lo, hi) begin < hi
        if hi != "..":
            params["dt_hi"] = hi
            where.append(f"({begin} IS NULL OR ({begin})::timestamptz {'<=' if len(parts) == 1 else '<'} :'dt_hi'::timestamptz)")
        if lo != "..":
            params["dt_lo"] = lo
            where.append(f"({end} IS NULL OR ({end})::timestamptz > :'dt_lo'::timestamptz)")
    else:
        where.append(time_clause(at))
    if local_id is not None:
        params["lid"] = local_id
        where.append("right(f.feature->>'id', length(:'lid') + 1) = '/' || :'lid'")
    bbox = q.pop("bbox", None)
    q.pop("bbox-crs", None)
    if bbox is not None:
        try:
            x1, y1, x2, y2 = [float(v) for v in bbox.split(",")]
        except ValueError:
            raise BadRequest("bbox: four numbers x1,y1,x2,y2 in EPSG:25832")
        params.update(x1=x1, y1=y1, x2=x2, y2=y2)
        where.append("f.feature->'place' IS NOT NULL AND ST_Intersects("
                     "ST_SetSRID(ST_GeomFromGeoJSON(f.feature->>'place'), 25832), "
                     "ST_MakeEnvelope(:x1, :y1, :x2, :y2, 25832))")
    try:
        limit = int(q.pop("limit", 100))
        offset = int(q.pop("offset", 0))
    except ValueError:
        raise BadRequest("limit and offset are whole numbers")
    if not (0 < limit <= 1000 and offset >= 0):
        raise BadRequest("limit: 1 to 1000; offset: 0 or more")
    for i, (k, v) in enumerate(q.items()):
        if not KEY_RE.match(k):
            raise BadRequest(f"unknown parameter {k}")
        params[f"k{i}"], params[f"v{i}"] = k, v
        p = f"f.feature->'properties'->:'k{i}'"
        where.append(f"({p} = to_jsonb(:'v{i}'::text) OR regexp_replace({p} #>> '{{}}', '/v/[0-9]+$', '') = :'v{i}' "
                     f"OR (jsonb_typeof({p}) = 'array' AND EXISTS (SELECT 1 FROM jsonb_array_elements_text({p}) e(x) "
                     f"WHERE e.x = :'v{i}' OR regexp_replace(e.x, '/v/[0-9]+$', '') = :'v{i}')))")
    sql = f"""WITH m AS (SELECT {as_published(at)} AS feature FROM {schema}.feature f WHERE {' AND '.join(where)})
SELECT jsonb_build_object('matched', (SELECT count(*) FROM m),
  'features', coalesce((SELECT jsonb_agg(feature ORDER BY feature->>'id', feature->>'versionId')
                        FROM (SELECT feature FROM m ORDER BY feature->>'id', feature->>'versionId' LIMIT {limit} OFFSET {offset}) x), '[]'))"""
    r = db.json(sql, **params)
    return r["matched"], r["features"], limit, offset


def resolve(db, uri, at):
    """The feature a Tellaria URI identifies, in whichever agency holds it; a version URI gives that version."""
    m = re.match(r"^https://([^/]+)/(.+?)(?:/v/([0-9]+))?$", uri or "")
    agency = next((a for a, c in AGENCIES.items() if m and c["host"] == m.group(1)), None)
    if agency is None:
        raise BadRequest("uri: not an identifier of a Tellaria agency")
    base, version = f"https://{m.group(1)}/{m.group(2)}", m.group(3)
    params, where = {"id": base}, ["f.id = :'id'"]
    if version:
        at = None                                  # a version URI names one version: it is returned as it is now
        params["ver"] = int(version)
        where.append("f.version = :ver")
    else:
        if at is not None and not TIME_RE.match(at):
            raise BadRequest("at: use an ISO 8601 date or time")
        if at is not None:
            params["at"] = at
        where.append(time_clause(at))
    f = db.json(f"SELECT {as_published(at)} FROM {agency}.feature f WHERE {' AND '.join(where)} LIMIT 1", **params)
    return agency, f


def changes(agency, since):
    """The change events an agency announced (CloudEvents 1.0), from the scenario."""
    host = AGENCIES[agency]["host"]
    out = []
    for d in sorted((ROOT / "scenario" / "tellaria" / "events").glob("E*")):
        p = d / "change-events.json"
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        for ev in data if isinstance(data, list) else data.get("events", [data]):
            if ev.get("source", "").startswith(f"https://{host}") and (since is None or ev.get("time", "") > since):
                out.append(ev)
    return sorted(out, key=lambda e: e.get("time", ""))


class Handler(BaseHTTPRequestHandler):
    db = None
    base = ""

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.command, self.path))

    def send(self, status, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False, indent=1).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{ctype}; charset=utf-8" if ctype.startswith(("text", "application/json")) else ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def collection(self, agency, c):
        """The description of one collection of an agency, or None when the agency holds nothing of that kind."""
        title, types = COLLECTIONS[c]
        n, _, _, _ = query_items(self.db, agency, types, {"limit": "1"})
        if not n:
            return None
        d = {"id": c, "title": title, "itemType": "feature", "featureTypes": types,
             "links": [self.link(f"/{agency}/collections/{c}", "self"),
                       self.link(f"/{agency}/collections/{c}/items", "items", typ="application/geo+json"),
                       self.link(f"/{agency}/collections/{c}/queryables", REL_QUERYABLES, "The properties to filter on", "application/schema+json")]}
        if c == "spatialunits":
            d["storageCrs"] = CRS
            d["extent"] = self.extent(agency, types)
        return d

    def extent(self, agency, types):
        """Where and when: the box around every version the agency ever published, so a map can stay put in time."""
        _, feats, _, _ = query_items(self.db, agency, types, {"datetime": "1900-01-01T00:00:00Z/..", "limit": "1000"})
        pts = []
        def walk(c):
            if c and isinstance(c[0], (int, float)): pts.append(c)
            else:
                for x in c or []: walk(x)
        for f in feats:
            walk((f.get("place") or {}).get("coordinates"))
        begins = sorted(b for f in feats for b in [(f.get("properties") or {}).get("beginLifespanVersion")] if b)
        ext = {}
        if pts:
            xs, ys = [p[0] for p in pts], [p[1] for p in pts]
            ext["spatial"] = {"bbox": [[min(xs), min(ys), max(xs), max(ys)]], "crs": CRS}
        if begins:
            ext["temporal"] = {"interval": [[begins[0], None]]}
        return ext

    def link(self, path, rel, title=None, typ="application/json"):
        l = {"href": f"{self.base}{path}", "rel": rel, "type": typ}
        if title:
            l["title"] = title
        return l

    def inverse_links(self, agency, f, q):
        """Links for association ends that the feature does not hold, computed here and never stored: a BAUnit's RRRs.
        The link keeps the moment asked for; for a version URI it asks for the RRRs during that version's lifespan."""
        if f.get("featureType") != "LA_BAUnit":
            return []
        p, params = f.get("properties") or {}, {"unit": f["id"]}
        if q.get("version"):                                        # resolved by version URI
            params["datetime"] = f"{p.get('beginLifespanVersion', '..')}/{p.get('endLifespanVersion', '..')}"
        elif q.get("at"):
            params["at"] = q["at"]
        elif q.get("datetime"):
            params["datetime"] = q["datetime"]
        return [self.link(f"/{agency}/collections/rrr/items?{urlencode(params)}", REL_RRR,
                          f"The RRRs of {f['id'].rsplit('/', 1)[-1]} (each names it in 'unit')", "application/geo+json")]

    def do_GET(self):
        url = urlparse(self.path)
        q = {k: v[-1] for k, v in parse_qs(url.query).items()}
        parts = [p for p in url.path.split("/") if p]
        try:
            if not parts:
                return self.send(200, {"title": "Tellaria data services (LADM Part 2 building blocks, informative example)",
                                       "links": [self.link(f"/{a}/", "service", c["title"]) for a, c in AGENCIES.items()]
                                       + [self.link("/app/", "app", "The app", "text/html"),
                                          self.link("/resolve?uri={uri}", "resolve", "Dereference a Tellaria URI")]})
            if parts[0] == "app":
                name = parts[1] if len(parts) > 1 else "index.html"
                f = HERE / "app" / name
                if not re.match(r"^[a-z0-9_.-]+$", name) or not f.is_file():
                    return self.send(404, {"code": "NotFound", "description": url.path})
                ctype = {"html": "text/html", "js": "text/javascript", "css": "text/css"}.get(name.rsplit(".", 1)[-1], "text/plain")
                return self.send(200, f.read_bytes(), ctype)
            if parts[0] == "resolve":
                agency, f = resolve(self.db, q.get("uri"), q.get("at"))
                if f is None:
                    return self.send(404, {"code": "NotFound", "description": f"no version of {q.get('uri')} at that time"})
                version = re.search(r"/v/[0-9]+$", q.get("uri") or "")
                f["links"] = ([self.link(f"/{agency}/", "service", AGENCIES[agency]["title"])]
                              + self.inverse_links(agency, f, {**q, "version": bool(version)}))
                return self.send(200, f, "application/geo+json")
            agency = parts[0]
            if agency not in AGENCIES:
                return self.send(404, {"code": "NotFound", "description": url.path})
            a = AGENCIES[agency]
            rest = parts[1:]
            if not rest:
                return self.send(200, {"title": a["title"], "description": "Data of one Tellaria agency as LADM Part 2 building blocks",
                                       "links": [self.link(f"/{agency}/", "self"), self.link(f"/{agency}/conformance", "conformance"),
                                                 self.link(f"/{agency}/collections", "data"), self.link(f"/{agency}/changes", "changes")]})
            if rest == ["conformance"]:
                return self.send(200, {"conformsTo": CONFORMANCE})
            if rest == ["changes"]:
                return self.send(200, {"source": f"https://{a['host']}/", "events": changes(agency, q.get("since"))})
            if rest == ["collections"]:
                cols = [c for c in (self.collection(agency, c) for c in COLLECTIONS) if c]
                return self.send(200, {"collections": cols})
            if len(rest) == 2 and rest[0] == "collections" and rest[1] in COLLECTIONS:
                c = self.collection(agency, rest[1])
                return self.send(200, c) if c else self.send(404, {"code": "NotFound", "description": url.path})
            if len(rest) == 3 and rest[0] == "collections" and rest[1] in COLLECTIONS and rest[2] == "queryables":
                props = QUERYABLES[rest[1]]
                return self.send(200, {"$schema": "https://json-schema.org/draft/2020-12/schema",
                                       "$id": f"{self.base}/{agency}/collections/{rest[1]}/queryables", "type": "object",
                                       "title": f"{COLLECTIONS[rest[1]][0]}: queryables",
                                       "description": "Filter with {property}={value}. A URI matches a property that equals it or a list that contains it.",
                                       "properties": props}, "application/schema+json")
            if len(rest) >= 3 and rest[0] == "collections" and rest[2] == "items" and rest[1] in COLLECTIONS:
                types = COLLECTIONS[rest[1]][1]
                if len(rest) == 4:
                    n, feats, _, _ = query_items(self.db, agency, types, dict(q), local_id=rest[3])
                    if not feats:
                        return self.send(404, {"code": "NotFound", "description": f"{rest[3]} at that time"})
                    feats[-1]["links"] = self.inverse_links(agency, feats[-1], q)
                    return self.send(200, feats[-1], "application/geo+json")
                qq = dict(q)
                n, feats, limit, offset = query_items(self.db, agency, types, qq)
                for f in feats:
                    links = self.inverse_links(agency, f, q)
                    if links:
                        f["links"] = links
                coll = {"type": "FeatureCollection", "numberMatched": n, "numberReturned": len(feats), "features": feats,
                        "links": [self.link(self.path, "self", typ="application/geo+json")]}
                if rest[1] == "spatialunits":
                    coll = {"type": "FeatureCollection", "coordRefSys": CRS, **{k: v for k, v in coll.items() if k != "type"}}
                if offset + limit < n:
                    nq = dict(q, offset=str(offset + limit))
                    coll["links"].append(self.link(f"/{agency}/collections/{rest[1]}/items?" + urlencode(nq),
                                                   "next", typ="application/geo+json"))
                return self.send(200, coll, "application/geo+json")
            return self.send(404, {"code": "NotFound", "description": url.path})
        except BadRequest as e:
            return self.send(400, {"code": "InvalidParameterValue", "description": str(e)})
        except RuntimeError as e:
            return self.send(500, {"code": "ServerError", "description": str(e)})


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--db", default=os.environ.get("LADM_DB", "ladm_part2_bblocks"))
    ap.add_argument("--host"), ap.add_argument("--user"), ap.add_argument("--psql")
    ap.add_argument("--pgport", help="PostgreSQL port")
    ap.add_argument("--port", type=int, default=8000, help="port of the services (default 8000)")
    a = ap.parse_args()
    env = dict(os.environ)
    for k, v in (("PGHOST", a.host), ("PGPORT", a.pgport), ("PGUSER", a.user)):
        if v:
            env[k] = v
    env["PGCLIENTENCODING"] = "UTF8"
    db = Database(a.db, find_psql(a.psql), env)
    try:
        db.json("SELECT 1")
    except RuntimeError as e:
        if "password" in str(e).lower() and "PGPASSWORD" not in env:
            env["PGPASSWORD"] = getpass.getpass("PostgreSQL password: ")
        try:
            db.json("SELECT 1")
        except RuntimeError as e2:
            sys.exit(f"Cannot use database {a.db}: {e2}\nRun implementation/postgis/test/run.py --keep first.")
    Handler.db = db
    Handler.base = f"http://localhost:{a.port}"
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    print(f"Tellaria data services on http://localhost:{a.port}/  -  the app: http://localhost:{a.port}/app/  (Ctrl+C to stop)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
