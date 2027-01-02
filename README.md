# LADM Part 2 Building Blocks

OGC Building Blocks for **ISO 19152-2:2025, Land Administration Domain Model (LADM), Part 2: Land registration**.
This register is input to **LADM Part 6, Implementation aspects**, developed in the OGC LADM Standards Working Group.

Status: work in progress. The blocks and examples are informative, not normative.

**Browse the register:** [viewer](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/) (every block with
its description, examples, schema, semantic uplift, validation results and dependency graph) ·
[validation report](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/tests/report.html) ·
[register.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json)

## Purpose

These blocks define how land registration data, as modelled in ISO 19152-2, is **exchanged**: its structure
(JSON Schema), its meaning (JSON-LD contexts and the LADM vocabulary) and the rules it must follow (SHACL).
Every example in this register is validated on every change, so the blocks are testable, not only descriptive.

### What "implementation" means here

Part 6 of LADM is called *Implementation aspects*, but neither Part 6 nor these blocks prescribe how an
organisation builds or stores its land administration system. An agency keeps its own database and software,
whatever they are. It conforms **at the interface**: the data its services publish, send or receive validates
against these blocks. Where land administration is split over several agencies, each agency conforms for the
objects it is responsible for, and refers to the objects of the others by URI.

The consequence is that everything an agency needs for its business processes becomes available through data
services that conform to these blocks, placed in front of its existing system. Other agencies, notaries, banks and
the public use the same services. One interface serves internal and external use, and the agency's own applications
no longer depend on how the database behind it is structured.

That one interface does four things: it **checks** what comes in against the blocks, **publishes** what goes out,
is **profiled** to the rules and code lists of the country or agency, and is the basis on which new applications
are **built**. The Tellaria profile and the PostGIS example in this register show how.

## Contents

| Folder | Content |
| --- | --- |
| `_sources/core`, `party`, `administrative`, `spatial-unit`, `survey` | Element blocks for the land registration classes of ISO 19152-1 and ISO 19152-2 |
| `_sources/vocabulary` | Provisional LADM terms (OWL) and code lists (SKOS), with SHACL rules for code values and shares |
| `_sources/exchange` | A feature collection for publishing data and sending change sets, and a change event (CloudEvents 1.0) |
| `_sources/profiles/tellaria` | The profile for **Tellaria**, a fictional jurisdiction where land administration is split over several agencies: rules per agency, national code lists, and the scenario datasets as examples |
| `scenario/tellaria` | The Tellaria datasets: each agency's data at baseline and after each of the six events of 2027, and the change sets and change events of each event |
| `implementation/postgis` | An informative example of the *publish* path: one PostGIS schema per agency, the scenario loaded, and views that emit block-conformant JSON |
| `implementation/filegdb` | An informative example with ESRI file geodatabases: one per agency, written with GDAL, the events recorded, and every export identical to the scenario datasets |
| `implementation/services` | Informative data services, one per agency, over the PostGIS example, and a small app with a map, a timeline and a console that shows every request |
| `workflows` | Informative process models of the six events: BPMN 2.0 files (one pool per organisation, with message flows between agencies) and a README with Mermaid views and the life cycles of sources, rights and spatial units |
| `tools` | Small scripts: checking a JSON file against a block, and redrawing the dependency diagrams (run automatically after every build) |
| `def` | Resolvable pages and Turtle for the provisional namespace |

Block identifiers start with `ogc.ladm.swg.`.

## How the blocks fit together

An arrow means "uses". The vocabulary blocks hold the LADM terms and code lists. The core blocks hold what all
classes share: data types, versioning and sources. The class blocks build on them, and the feature collection brings
the classes together for exchange. Country and agency profiles, such as the Tellaria profile, sit on top of the
generic blocks: see [USAGE.md](USAGE.md#write-a-country-or-agency-profile).

<!-- deps:generic:start -->
```mermaid
flowchart BT
  subgraph vocabulary["Vocabulary"]
    vocabulary_codelists["code lists"]
    vocabulary_part1["Part 1 terms"]
    vocabulary_part2["Part 2 terms"]
  end
  subgraph core["Core"]
    core_datatypes["data types"]
    core_source["LA_Source"]
    core_versioned_object["VersionedObject"]
  end
  subgraph party["Party"]
    party_group_party["LA_GroupParty"]
    party_party["LA_Party"]
  end
  subgraph administrative["Administrative"]
    administrative_administrative_source["LA_AdministrativeSource"]
    administrative_baunit["LA_BAUnit"]
    administrative_mortgage["LA_Mortgage"]
    administrative_responsibility["LA_Responsibility"]
    administrative_restriction["LA_Restriction"]
    administrative_right["LA_Right"]
    administrative_rrr["LA_RRR"]
  end
  subgraph spatial_unit["Spatial unit"]
    spatial_unit_legal_space_building_unit["LA_LegalSpaceBuildingUnit"]
    spatial_unit_legal_space_parcel["LA_LegalSpaceParcel"]
    spatial_unit_spatial_unit["LA_SpatialUnit"]
  end
  subgraph survey["Surveying"]
    survey_spatial_source["LA_SpatialSource"]
  end
  subgraph exchange["Exchange"]
    exchange_change_event["change event"]
    exchange_feature_collection["feature collection"]
  end
  administrative_administrative_source --> core_source
  administrative_baunit --> core_versioned_object
  administrative_mortgage --> administrative_restriction
  administrative_mortgage --> vocabulary_part2
  administrative_responsibility --> administrative_rrr
  administrative_restriction --> administrative_rrr
  administrative_right --> administrative_rrr
  administrative_rrr --> core_versioned_object
  core_source --> core_datatypes
  core_source --> vocabulary_part1
  core_versioned_object --> core_datatypes
  core_versioned_object --> vocabulary_part1
  exchange_feature_collection --> administrative_administrative_source
  exchange_feature_collection --> administrative_baunit
  exchange_feature_collection --> administrative_mortgage
  exchange_feature_collection --> administrative_responsibility
  exchange_feature_collection --> administrative_right
  exchange_feature_collection --> party_group_party
  exchange_feature_collection --> spatial_unit_legal_space_building_unit
  exchange_feature_collection --> spatial_unit_legal_space_parcel
  exchange_feature_collection --> survey_spatial_source
  party_group_party --> party_party
  party_party --> core_versioned_object
  spatial_unit_legal_space_building_unit --> spatial_unit_spatial_unit
  spatial_unit_legal_space_building_unit --> vocabulary_part2
  spatial_unit_legal_space_parcel --> spatial_unit_spatial_unit
  spatial_unit_legal_space_parcel --> vocabulary_part2
  spatial_unit_spatial_unit --> core_versioned_object
  survey_spatial_source --> core_source
  survey_spatial_source --> vocabulary_part2
  vocabulary_part1 --> vocabulary_codelists
  vocabulary_part2 --> vocabulary_part1
```

LA_BAUnit, LA_RRR, LA_Source, LA_Party, LA_SpatialUnit also build on `ogc.geo.json-fg.feature` from the OGC register; the blocks that use them inherit it.
<!-- deps:generic:end -->

The [viewer](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/) shows the dependencies of each block on
its own page.

## Provisional namespace

The terms for the LADM classes, attributes and code lists are published in this register under
`https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/` (`def/part1`, `def/part2` and `def/codelist/`).
This namespace is **provisional**: no ISO/TC 211 namespace exists for ISO 19152-1 and ISO 19152-2, and the
OGC LADM DWG and SWG have not yet decided on a permanent one. When they do, the terms will move and an
equivalence mapping from the old terms will be published. Definitions are taken from the UML model of ISO 19152-1 and ISO 19152-2.

## Related work

- [ladm-schemas](https://github.com/svranic/ladm-schemas) - JSON Schemas for LADM on JSON-FG, used as the starting point for these blocks.
- [OGC Land parcels register](https://defs-dev.opengis.net/bblocks-meta-register/orgs/ogc/registers/land-parcels) (`ogc.ladm.land-parcels`).
- [ICSM 3D CSDM](https://github.com/icsm-au/3d-csdm-common).

## Building

Every push to `master` runs the OGC Building Blocks postprocessor in GitHub Actions and publishes the register to GitHub Pages.
See [USAGE.md](USAGE.md) for how to use and contribute to the blocks, and the [OGC Building Blocks documentation](https://ogcincubator.github.io/bblocks-docs/).
