# Data services and a small app

An informative example, not part of ISO 19152: the data of the Tellaria agencies served as the building blocks
define it, one service per agency, and a small app that uses the three services together. It shows the *publish*
and *build on* sides of the interface described in the README of the register: the agency keeps its database, the
services in front of it publish block-conformant data, and applications are built on those services only.

## Run it

You need Python 3, `psql`, and the database that the PostGIS test leaves behind:

```shell
python implementation/postgis/test/run.py --user postgres --keep
python implementation/services/server.py --user postgres
```

Then open <http://localhost:8000/app/>. The server asks for the PostgreSQL password once, unless `PGPASSWORD`
provides it; `--port` changes the port of the services, `--db` the database. It is a development server on
localhost, not for production.

## The services

| Path | What it returns |
| --- | --- |
| `/registry/`, `/cadastre/`, `/municipality/` | The landing page of each agency's service. Each service reads only its own schema |
| `…/conformance` | The standards the service follows: OGC API – Features (core, GeoJSON, queryables) and JSON-FG |
| `…/collections` | The agency's collections: `parties`, `baunits`, `rrr`, `sources`, `spatialunits`, as far as it holds them |
| `…/collections/{c}` | One collection, with links to its items and its queryables. For spatial units also its extent: the box around every version ever published, and when the first began |
| `…/collections/{c}/queryables` | The properties the collection can be filtered on, as a JSON Schema (OGC API – Features Part 3). For BAUnits: `type` and `su`, the reference that lets another agency find the BAUnits of its spatial unit |
| `…/collections/{c}/items` | A feature collection of block features |
| `…/collections/{c}/items/{localId}` | One block feature, such as `/registry/collections/rrr/items/R-0013` |
| `…/changes` | The change events the agency announced (CloudEvents 1.0), with a link to each change set |
| `/resolve?uri={URI}` | The feature a Tellaria URI identifies, at whichever agency holds it. A version URI (`{URI}/v/{n}`) returns that version. It stands in for the `.example` domains, which do not resolve on the web |

Every feature has `id`, the URI of the object, and `versionId`, the URI of the version (`{id}/v/{n}`).

**A BAUnit comes with a link to its RRRs.** The association between a BAUnit and its RRRs is written at the RRR
end: each RRR names its BAUnit in `unit`, and the BAUnit record does not list its RRRs. So that a client does not
need to know how to ask, every BAUnit in a response carries a link to the query that finds them, with the
association role as its relation type:

```json
"links": [{ "rel": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.rrr",
            "href": "http://localhost:8000/registry/collections/rrr/items?unit=https%3A%2F%2Fid.registry.tellaria.example%2Fbaunit%2FB-101",
            "type": "application/geo+json", "title": "The RRRs of B-101 (each names it in 'unit')" }]
```

The link is computed by the service and not stored, so it cannot disagree with the data. It keeps the moment
asked for (`at` or `datetime`); for a version URI it asks for the RRRs during that version's lifespan. The link
works within one agency, because the agency holds both ends. Across agencies the referenced agency does not link
back: the Cadastre's parcel has no link to the Registry's BAUnits. The Registry instead publishes `su` as a
queryable, so that a client that starts from a parcel can ask it.

Query parameters for items and `/resolve`:

| Parameter | Meaning |
| --- | --- |
| `at=2027-06-01T00:00:00Z` | The data as the agency published it at that moment: the versions valid then, without an end they only got later. Without `at`: the versions that have not ended |
| `datetime=2020-01-01T00:00:00Z/..` | Every version whose lifespan overlaps the instant or the interval (OGC API – Features), ended versions included and with their ends; `..` leaves a side open. Not together with `at` |
| `bbox=x1,y1,x2,y2` | Features whose geometry intersects the box, in EPSG:25832, the coordinate reference system of the data |
| `{property}={value}` | Features whose property equals the value or, for a list, contains it; a version URI matches its object. For example `su=https://id.cadastre.tellaria.example/spatialunit/A-102` |
| `limit`, `offset` | Paging: 100 features by default, at most 1000; a `next` link when there are more |

Errors are JSON with a code and a description (400 for a wrong parameter, 404 for nothing found).

## The app

`app/index.html` is one page without external libraries, so it also works offline.

- **The timeline** comes from the change events of the three agencies. A click shows the data as at that moment.
- **The map** draws the Cadastre's parcels and building units and the Municipality's zones. There is no base map:
  Tellaria and its coordinates are invented.
- **A click on a parcel** follows the references the way a client of three agencies would. It asks the Registry
  which BAUnits refer to the parcel (`su`, one of the Registry's queryables, which the app reads at the start), then
  follows each BAUnit's link to its rights, restrictions and responsibilities, and resolves each party by its URI.
  It also asks the Municipality which zones overlap the parcel, and follows the links to their restrictions. The
  other spatial units of the same BAUnit are shaded on the map: 7 Mill Lane (B-105) has a house parcel, A-105, and
  a detached garden, A-109. A BAUnit that refers to a version the Cadastre has since replaced says so.
- **In the details**, a BAUnit's identifier resolves the BAUnit, and *link LA_BAUnit.rrr* follows the link the
  service put on it, so both responses can be shown in the console without typing.
- **The map frame** is the extent of both agencies' spatial units over all versions, read once at the start, so
  nothing moves when the timeline reaches a date with more or fewer objects, such as the heritage zone of E5.
- **The console** shows each action (a click on the map, on the timeline or on a URI) as a heading, followed by the
  requests it caused, numbered in order, each with its agency, status, time, number of features and the reason for
  the request: "Registry: the BAUnits whose su refers to A-102". A click on a request shows its answer, with the
  keys inside `properties` in bold. Every Tellaria URI in an answer is a link: a click resolves it at the agency
  that holds the object, which is how you follow a reference from one agency to another by hand. **Clear** empties
  the console, to show a single interaction; you can also type any path and send your own request.

`?at=2027-03-01&select=A-104` in the app's address opens a moment and a parcel directly, which helps in a
presentation: A-104 before the subdivision, with its owner and the right of way for B-105; `?select=A-106` after
the heritage zone; `?at=2027-12-06&select=A-109` between the Cadastre's correction of the garden and the Registry's
new version of B-105, which still refers to A-109/v/1.

## What is not here

- **Checking what comes in**, the third function of the interface: a service that validates posted data against
  the blocks before the agency records it. `tools/check_json.py` does the JSON Schema part.
- **Change sets as live data**: `/changes` serves the change events of the scenario; the change sets they link to
  are the files in `scenario/tellaria/events`.
- **Transport of change events**: the events are listed, not pushed (webhooks or a message broker would).
