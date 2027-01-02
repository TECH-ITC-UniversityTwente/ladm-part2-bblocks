# PostGIS example: publishing Tellaria from agency databases

**Informative.** This is one way an agency can publish its data according to the LADM Part 2 building blocks.
It is not part of ISO 19152 and not a prescribed design: each agency keeps its own system and only has to
make sure that what it publishes validates against the blocks. An agency with another database follows the
same pattern: map its tables to the block properties, and publish the result.

## What is here

| File | Content |
| --- | --- |
| `sql/00-extensions.sql` | PostGIS, `btree_gist`, and a helper that writes timestamps in UTC |
| `sql/01-codelists.sql` | Schema `codelist`: the LADM code lists and the Tellaria extensions, with labels in English and French |
| `sql/02-registry.sql`, `03-cadastre.sql`, `04-municipality.sql` | One schema per agency, each with the same tables and views |
| `sql/05-baseline.sql` | The registers on 1 January 2027 |
| `sql/events/E1.sql` to `E6.sql` | The six events of 2027, one transaction per agency |
| `test/run.py`, `test/compare.py` | The round-trip test (see Testing); `test/run.sh` calls it from bash |
| `demo/queries.sql` | Queries for a demo in pgAdmin (see Demo in pgAdmin) |
| `test/postgis-shim.sql` | Stand-in for PostGIS, for running the test on plain PostgreSQL |

Run the files in that order with `psql`, then the events in order.

## Design

- **One schema per agency** (`registry`, `cadastre`, `municipality`), standing in for three separate databases.
  Every schema has the same tables; each agency fills the ones it is responsible for.
- **Identifiers**: `object` lists every identifier the agency has minted. References inside the schema are
  foreign keys to it. References to another agency's objects are URIs without a foreign key, because another
  agency's database cannot be referenced; the view `dangling_reference` lists own references that do not resolve.
- **Versions**: a versioned table has one row per version, keyed by `id` and `version`; the `feature` view
  publishes the version URI (`{id}/v/{version}`) as `versionId`. A `lifespan` range with an exclusion constraint
  makes sure that two versions of one object cannot overlap in time. A version that has ended must name the source
  that ended it. In E6 the garden parcel A-109 and the BAUnit B-105 get a second version.
- **Rules on the data**: ISO 19152-1 gives a BAUnit 1..* RRRs, but each RRR holds the reference to its BAUnit.
  The view `baunit_without_rrr` lists current BAUnits without a current RRR; it must be empty.
- **Code values** are concept URIs with a foreign key to `codelist.concept`. Labels are looked up, not stored.
- **Publishing**: the view `feature` turns every row into a feature exactly as the blocks define it, and
  `collection()` returns the agency's data as one feature collection.

### Mapping: block property to column

| Block | Property | Table and column |
| --- | --- | --- |
| all versioned classes | `versionId` | `id` + `version` |
| all versioned classes | `beginLifespanVersion`, `endLifespanVersion`, `beginEvent`, `endEvent`, `derivedFrom` | `begin_lifespan`, `end_lifespan`, `begin_event`, `end_event`, `derived_from` |
| LA_Party, LA_GroupParty | `pID`, `type`, `name`, `extPID`, `role`, `unit` | `party.pid_ns` + `pid_local`, `party_type`, `name`, `ext_pid`, `roles`, `units` |
| LA_GroupParty | `groupID`, `groupType`, `parties` | `party.group_id_ns` + `group_id_local`, `group_type`; table `party_member` |
| LA_BAUnit | `uID`, `name`, `type`, `su`, `rrr`, `source` | `baunit.uid_ns` + `uid_local`, `name`, `baunit_type`, `su`, `rrr`, `sources` |
| LA_Right, LA_Restriction, LA_Responsibility | `rID`, `type`, `share`, `party`, `unit`, `source` | `rrr.rid_ns` + `rid_local`, `rrr_type`, `share_num` + `share_den`, `party`, `unit`, `sources` |
| LA_Mortgage | `amount`, `interestRate`, `ranking`, `mortgageType`, `right` | `rrr.amount_value` + `amount_currency`, `interest_rate`, `ranking`, `mortgage_type`, `encumbered_rights` |
| LA_AdministrativeSource | `sID`, `type`, `availabilityStatus`, `acceptance`, `recordation`, `conveyancer` | `admin_source.sid_ns` + `sid_local`, `source_type`, `availability_status`, `acceptance`, `recordation`, `conveyancer` |
| LA_SpatialSource | `sID`, `type`, `submission`, `acceptance` | `spatial_source.*` |
| LA_SpatialUnit and subclasses | `suID`, `label`, `area`, `dimension`, `extAddressID`, `level`, `place` | `spatial_unit.suid_ns` + `suid_local`, `label`, `area_size` + `area_type`, `dimension`, `ext_address`, `level`, `geom` |
| LA_LegalSpaceParcel | `type` | `spatial_unit.use_type` |
| LA_LegalSpaceBuildingUnit | `type`, `extPhysicalBuildingUnitID` | `spatial_unit.bu_type`, `ext_physical_bu` |

An agency with an existing database writes the same kind of table for its own columns. The table is the
core of its conformance documentation.

## Serving through OGC API - Features

`collection()` and the `feature` view give the features as the blocks define them, JSON-FG members
(`featureType`, `place`, `coordRefSys`) included. A thin service that returns these, one collection per
class or per agency, is enough. General-purpose servers such as pygeoapi or pg_featureserv build their own
GeoJSON from table columns and do not write JSON-FG members or nested LADM values; they need a template
or a custom provider to produce block-conformant output.

## Testing

`test/run.py` loads everything into a new database, applies the six events, exports `collection()` of every
agency after each step and compares the exports with the scenario datasets in `scenario/tellaria/snapshots`,
version by version. It also checks that no own reference dangles, that every current BAUnit has a current RRR,
and that the exclusion constraint refuses an overlapping version, and it fails if any check fails. It needs Python 3 and `psql`, nothing else.

The workflow `.github/workflows/postgis-example.yml` runs the test on PostGIS, using the `postgis/postgis`
Docker image, whenever this folder or the scenario changes. The result is in the summary of the run under
Actions.

To run it on your own PostgreSQL server with PostGIS, from the repository root:

```shell
python implementation/postgis/test/run.py --user postgres
```

- The script asks for the password, unless `PGPASSWORD` or a pgpass file provides it. `--host` and `--port`
  default to the local server; the user needs the right to create databases.
- On Windows, `psql` is found in the PostgreSQL installation folder if it is not on `PATH`.
- The test creates the database `ladm_part2_bblocks` (`--db` for another name) and drops it at the end. Add
  `--keep` to keep it for a look at the tables, the `feature` views or the demo queries below. It only ever drops
  a database it created itself: if a database of that name exists without its mark, the test stops.
- On plain PostgreSQL without PostGIS, add `--shim`: `test/postgis-shim.sql` then keeps geometry as GeoJSON,
  so the PostGIS functions themselves are not tested.

## Demo in pgAdmin

[`demo/queries.sql`](demo/queries.sql) has queries for the database that `run.py --keep` leaves behind. Each
returns one JSON value, with code list labels in English or French and an optional moment in time:

1. **The RRRs of a spatial unit or BAUnit**: the BAUnits that refer to the spatial unit (Registry to Cadastre, by
   URI), their rights, restrictions and responsibilities with parties, and the public-law restrictions of the
   Municipality whose zone overlaps the spatial unit (by geometry, with `ST_Intersects`).
2. **The parties of an RRR**: the party with its type, roles and pseudonymous identifiers, the members and
   shares of a group party, and the sources of the RRR with their conveyancers.
3. **Look-ups**: the spatial units and RRRs to pick keys from, and the geometries for pgAdmin's Geometry Viewer.

Try A-104 with `at` set to `'2027-03-01'` and then to `'2027-08-01'`: the subdivision of the scenario ends
the parcel, its BAUnit and its rights, and A-107 and A-108 begin.
