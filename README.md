# LADM Part 2 Building Blocks

OGC Building Blocks for **ISO 19152-2:2025, Land Administration Domain Model (LADM), Part 2: Land registration**.
This register is input to **LADM Part 6, Implementation aspects**, developed in the OGC LADM Standards Working Group.

Status: work in progress. The blocks and examples are informative, not normative.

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
| `scenario/tellaria` | The Tellaria datasets: each agency's data at baseline and after each of the five events of 2027, and the change sets and change events of each event |
| `implementation/postgis` | An informative example of the *publish* path: one PostGIS schema per agency, the scenario loaded, and views that emit block-conformant JSON |
| `workflows` | Informative process models of the five events: BPMN 2.0 files (one pool per organisation, with message flows between agencies) and a README with Mermaid views and the life cycles of sources, rights and spatial units |
| `def` | Resolvable pages and Turtle for the provisional namespace |

Block identifiers start with `ogc.ladm.swg.`.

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
See [USAGE.md](USAGE.md) and the [OGC Building Blocks documentation](https://ogcincubator.github.io/bblocks-docs/).
