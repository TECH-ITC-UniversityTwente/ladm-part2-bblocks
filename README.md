# LADM Part 2 Building Blocks

OGC Building Blocks for **ISO 19152-2:2025, Land Administration Domain Model (LADM), Part 2: Land registration**.
This register is input to **LADM Part 6, Implementation aspects**, developed in the OGC LADM Standards Working Group.

Status: work in progress. The blocks and examples are informative, not normative.

## Contents

- Element blocks for the Part 2 land registration classes: parties, basic administrative units, rights, restrictions and responsibilities, spatial units and sources.
- Code list blocks, with code values exchanged as concept URIs.
- A profile for **Tellaria**, a fictional jurisdiction where land administration is split over several agencies. Its parties, parcels and events are the shared worked example for encodings, code lists and workflows.

Block identifiers start with `ogc.ladm.swg.`.

## Related work

- [ladm-schemas](https://github.com/svranic/ladm-schemas) - JSON Schemas for LADM on JSON-FG, used as the starting point for these blocks.
- [OGC Land parcels register](https://defs-dev.opengis.net/bblocks-meta-register/orgs/ogc/registers/land-parcels) (`ogc.ladm.land-parcels`).
- [ICSM 3D CSDM](https://github.com/icsm-au/3d-csdm-common).

## Building

Every push to `master` runs the OGC Building Blocks postprocessor in GitHub Actions and publishes the register to GitHub Pages.
See [USAGE.md](USAGE.md) and the [OGC Building Blocks documentation](https://ogcincubator.github.io/bblocks-docs/).
