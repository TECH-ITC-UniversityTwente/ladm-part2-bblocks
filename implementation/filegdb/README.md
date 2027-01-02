# File geodatabase example

An informative example, not part of ISO 19152: the Tellaria agencies keep their data in ESRI file geodatabases,
and publish exactly the data of the building blocks. It shows that the baseline of the register (several agencies,
versions, identifiers as URIs, code values as URIs) fits the storage that most land administration agencies use,
and where a file geodatabase needs help to keep the rules.

## What it does

`run.py` creates one file geodatabase per agency (`registry.gdb`, `cadastre.gdb`, `municipality.gdb`), loads each
agency's baseline, and records the six events by applying the agency's change sets in order, as its own system
would. After every step it exports the agency's data as block JSON and compares it, version by version, with the
scenario datasets in `scenario/tellaria/snapshots`. It also checks that no reference inside an agency dangles, that
every code value is in its coded-value domain, that every current BAUnit has a current RRR, and that a version
overlapping another is refused.

```shell
python implementation/filegdb/run.py --out gdb      # keeps gdb/registry.gdb, gdb/cadastre.gdb, gdb/municipality.gdb
```

It needs Python 3 and GDAL 3.6 or later with its Python bindings (the OpenFileGDB driver writes file geodatabases
without ArcGIS). The workflow `.github/workflows/filegdb-example.yml` runs it on every change to this folder or to the
scenario, and keeps the three geodatabases as a download of the run, to open in ArcGIS Pro or QGIS.
`--store standin` runs the same test without GDAL, on SQLite that imitates a file geodatabase (for development).

## The design

| Block JSON | File geodatabase |
| --- | --- |
| An agency's objects | One geodatabase per agency, with the same tables in each: `party`, `baunit`, `rrr`, `admin_source`, `spatial_source`, and the feature class `spatial_unit` (polygons, EPSG:25832) |
| `id` and `versionId` (URIs) | `object_uri`, `version` and `version_uri` (`{URI}/v/{n}`): one row per version; ObjectID and GlobalID stay internal |
| Oid (`rID`, `suID` …) | Two fields: `rid_ns`, `rid_local` |
| Fraction, amount | Two fields: `share_num`, `share_den`; `amount_value`, `amount_currency` |
| Lists (`source`, `su`, `parties`, `area` …) | Related tables, one row per item with its position, keyed by the parent's `version_uri`; composite one-to-many relationship classes where GDAL can create them |
| Code values (concept URIs) | Text fields holding the URI, with a coded-value domain per code list (URI to English label), generic and Tellaria values together |
| The `type` of an RRR | `right_type`, `restriction_type` or `responsibility_type`: one field per code list, because a field carries one domain |
| Lifespans and events | `begin_lifespan`, `end_lifespan` (date fields, UTC), `begin_event`, `end_event` |
| References to other agencies | URIs in text fields, without a relationship class |

`mapping.py` holds the mapping, field by field; `store.py` the geodatabase access.

## What the example shows

- **Versions are kept by the loader, not by the geodatabase.** A file geodatabase has no constraint that stops two
  versions of one object from overlapping in time, as PostGIS's exclusion constraint does; ESRI's own versioning and
  archiving need an enterprise geodatabase. In ArcGIS the rule would be an attribute rule or the service in front.
- **Times need a convention.** Classic geodatabase date fields carry no time zone. The example stores UTC and writes
  `Z` on export; an agency that stores local time must convert at the interface.
- **Geometry comes back in ESRI's form.** Polygons are returned as multipolygons with the exterior ring clockwise
  and coordinates on the geodatabase's XY grid (0.1 mm by default). The export turns them back into GeoJSON order
  (counter-clockwise, RFC 7946) and rounds to the grid, so that the data is identical to the blocks.
- **One domain per field, one label per value.** An RRR table that holds rights, restrictions and responsibilities
  needs a field per code list, or ArcGIS subtypes, which GDAL cannot create. A coded-value domain has one label per
  value, so the multilingual labels of the code lists stay in the code lists, not in the geodatabase.
- **Record each event as one transaction.** In a first version the loader read the geodatabase while still writing
  to it, and two exports came back with wrong list items. Now each event is written and the geodatabase closed
  before anything is read, as an agency's system would commit; exports read committed data only.
- **A new version is a new row.** In E6 the garden parcel A-109 and the BAUnit B-105 get a second version: the
  loader closes version 1 and adds version 2, with new rows in the related tables, because the rows of a recorded
  version do not change. The loader takes the version number from `versionId` and refuses one that does not follow.
- **The BAUnit's RRRs are found by query.** The RRR table holds the reference to the BAUnit; the rule that every
  current BAUnit has a current RRR is checked on the agency's data, as the PostGIS view `baunit_without_rrr` does.
- **Lists become related tables.** The blocks' lists have no place in a row; the related tables carry the position,
  so that the order of a list survives the round trip.

## Not covered

ArcGIS itself: the geodatabases are written with GDAL, and the test reads them back with GDAL. Opening them in
ArcGIS Pro is the check an ESRI user can add. Publishing from ArcGIS (feature services, OGC API – Features) would
need a mapping to the block JSON like the export here.
