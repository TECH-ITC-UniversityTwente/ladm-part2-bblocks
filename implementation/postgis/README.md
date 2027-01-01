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
| `sql/events/E1.sql` to `E5.sql` | The five events of 2027, one transaction per agency |
| `test/run.sh`, `test/compare.py` | The round-trip test (see Testing) |
| `test/postgis-shim.sql` | Stand-in for PostGIS, for running the test on plain PostgreSQL |

Run the files in that order with `psql`, then the events in order.

## Design

- **One schema per agency** (`registry`, `cadastre`, `municipality`), standing in for three separate databases.
  Every schema has the same tables; each agency fills the ones it is responsible for.
- **Identifiers**: `object` lists every identifier the agency has minted. References inside the schema are
  foreign keys to it. References to another agency's objects are URIs without a foreign key, because another
  agency's database cannot be referenced; the view `dangling_reference` lists own references that do not resolve.
- **Versions**: each versioned table has a `lifespan` range and an exclusion constraint, so two versions of one
  object cannot overlap in time. A version that has ended must name the source that ended it.
- **Code values** are concept URIs with a foreign key to `codelist.concept`. Labels are looked up, not stored.
- **Publishing**: the view `feature` turns every row into a feature exactly as the blocks define it, and
  `collection()` returns the agency's data as one feature collection.

### Mapping: block property to column

| Block | Property | Table and column |
| --- | --- | --- |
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

`test/run.sh` loads everything, applies the five events, exports `collection()` of every agency after each step
and compares the exports with the scenario datasets in `scenario/tellaria/snapshots`, feature by feature
(`test/compare.py`). It also checks that no own reference dangles and that the exclusion constraint refuses an
overlapping version, and it fails if any check fails.

The workflow `.github/workflows/postgis-example.yml` runs the test on PostGIS, using the `postgis/postgis`
Docker image, whenever this folder or the scenario changes. The result is in the summary of the run under
Actions. To run it against your own PostgreSQL database with PostGIS:

```shell
PGHOST=localhost PGUSER=postgres PGPASSWORD=... bash implementation/postgis/test/run.sh
```

On plain PostgreSQL without PostGIS, add `--shim`. `test/postgis-shim.sql` then keeps geometry as GeoJSON,
so the PostGIS functions themselves are not tested.
