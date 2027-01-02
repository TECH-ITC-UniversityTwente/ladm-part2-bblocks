# Using the LADM Part 2 building blocks

This guide is for the LADM community: land agencies, the software suppliers that work for them, and people who
write a country or agency profile. It explains what the register publishes, how to check data against it, how to
exchange data with it, and how to write a profile. Everything here is informative input to LADM Part 6; nothing
in it is part of ISO 19152.

For what the blocks are for, see the [README](README.md). For the general mechanics of OGC Building Blocks,
see the [OGC Building Blocks documentation](https://ogcincubator.github.io/bblocks-docs/).

## What a block gives you

A building block is one piece of the LADM exchange format, usually one class (LA_Right, LA_BAUnit,
LA_SpatialUnit, and so on). Each block is published with everything needed to produce or check data for it:

| Part | What it is for | Where to find it |
| --- | --- | --- |
| JSON Schema | The structure of a feature: property names, types, required fields | `build/annotated/ladm/swg/{path}/schema.json` |
| JSON-LD context | What each property means, as a term of the LADM vocabulary | `build/annotated/ladm/swg/{path}/context.jsonld` |
| Semantic uplift step | A small `jq` step that qualifies property names by their LADM class before the context is applied | `semanticUplift` of the block in `build/register.json` |
| SHACL shapes | Rules the JSON Schema cannot express, such as code values from the right code list or shares that add up | `shaclShapes` of the block in `build/register.json` |
| Examples and tests | Valid data, and data that must fail, checked on every change | The block's page in the [viewer](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/) and the [validation report](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/tests/report.html) |

All paths are relative to `https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/`. `{path}` is the
block's identifier without `ogc.ladm.swg.`, with the dots written as slashes: the block
`ogc.ladm.swg.administrative.right` has its schema at `build/annotated/ladm/swg/administrative/right/schema.json`.
`build/register.json` lists every block with all of these links.

The terms and code lists are in a **provisional namespace** (see the README). Their URIs will change once the
OGC LADM DWG and SWG decide on a permanent one.

### Which block to use

| You have | Use the block |
| --- | --- |
| One object: a right, a parcel, a deed | The class block, such as `administrative.right` or `spatial-unit.legal-space-parcel` |
| A dataset, or the changes one agency sends after an event | `exchange.feature-collection` |
| A notice that changes were recorded | `exchange.change-event` |
| Data from Tellaria, the worked example | The matching block under `profiles.tellaria` |

The [README](README.md#how-the-blocks-fit-together) shows how the blocks depend on each other. The viewer shows
the same dependencies for each block on its own page.

## Check data against the blocks

A check has two levels. Most systems start with the first.

**1. Structure, with JSON Schema.** Any JSON Schema validator that supports draft 2020-12 and can fetch referenced
schemas will do. [`tools/check_json.py`](tools/check_json.py) is a small Python example:

```shell
pip install jsonschema referencing requests pyyaml
python tools/check_json.py profiles.tellaria.feature-collection scenario/tellaria/events/E1/registry.json
```

It prints each error with the place in the data where it occurs, for example
`features/2/properties/share - 'half' is not of type 'object'`, and the number of errors.

**2. Meaning and rules, with RDF and SHACL.** Apply the block's semantic uplift step to the JSON, read the result
as JSON-LD with the block's context, and validate the RDF with the block's SHACL shapes (for example with
[pySHACL](https://github.com/RDFLib/pySHACL)). This catches what JSON Schema cannot: a code value that is not in
the code list, or current ownership shares of a BAUnit that do not add up to 1. Rules that span several objects
can only be checked on a feature collection, not on a single feature.

The register does both levels itself for every example and test. The simplest way to check your own data at both
levels is therefore to add it as a test to a profile block (see below) and read the validation report.

## Publish and exchange data

The blocks describe what crosses the boundary of a system. How an agency stores its data stays its own choice.

- **Codes are URIs.** A code value is the URI of a concept in a code list, for example
  `https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership`.
  Labels in each language come from the code list, not from the data.
- **Each agency mints its own identifiers** and refers to the objects of other agencies by their URIs. Where a
  reference is legal evidence, it points to a specific version: `{URI}/v/{n}`. Every version states its own version
  URI in `versionId`, next to the object's `id`; in RDF the version URI identifies the version, so the versions of
  one object stay apart.
- **Changes travel as change sets.** After an event, each agency publishes one feature collection with the
  versions it started and ended, and announces it with a change event (CloudEvents 1.0). Receivers read the data
  from the agency that holds it; the event carries no copy. See `scenario/tellaria/events/` for the six events.
- **Services and applications build on the same data.** [`implementation/services`](implementation/services) serves
  each agency's data as block features, with an app that combines the three agencies by following URIs.
- **Existing databases can publish block data.** [`implementation/postgis`](implementation/postgis) shows one
  way: views over an ordinary relational design that emit exactly the block JSON.
- **The processes behind the data** are modelled in [`workflows`](workflows): who records what, in which order,
  and which messages pass between agencies.

## Write a country or agency profile

A profile makes the generic blocks stricter for one jurisdiction: which agency holds which objects, which
identifiers are allowed, which national code values exist, and which rules apply across objects. Data that
conforms to a profile still conforms to the generic blocks.

Tellaria, the fictional jurisdiction of the worked example, is the template. Each Tellaria block is a profile of
one generic block and uses the Tellaria code list extensions, which in turn extend the LADM code lists:

<!-- deps:profile:start -->
```mermaid
flowchart LR
  g["LA_Right<br/><small>ogc.ladm.swg.administrative.right</small>"]
  t["Tellaria LA_Right<br/><small>ogc.ladm.swg.profiles.tellaria.right</small>"]
  c["Tellaria code list extensions"]
  v["LADM code lists"]
  gfc["feature collection"]
  tfc["Tellaria feature collection"]
  t -. profile of .-> g
  t --> c
  c -. extends .-> v
  tfc -. profile of .-> gfc
  tfc -- "uses every Tellaria block" --> t
```

| Tellaria block | Profile of | What the profile adds |
| --- | --- | --- |
| [`profiles.tellaria.administrative-source`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.administrative-source) | [`administrative.administrative-source`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.administrative.administrative-source) | Deeds are held by the Registry; permits and decisions by the Municipality. |
| [`profiles.tellaria.baunit`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.baunit) | [`administrative.baunit`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.administrative.baunit) | BAUnits are held by the Registry, or by the Municipality for public-law zones. A BAUnit refers to a specific version of each of its spatial units, because the reference is legal evidence; when one of them gets a new version, the Registry records a new version of the BAUnit. Every version records when it began and states its version URI. |
| [`profiles.tellaria.dataset`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.dataset) | [`profiles.tellaria.feature-collection`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.feature-collection) | Everything one Tellaria agency publishes, with all versions. Adds the rule that every current BAUnit has at least one current RRR, which only a complete dataset can satisfy. |
| [`profiles.tellaria.feature-collection`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.feature-collection) | [`exchange.feature-collection`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.exchange.feature-collection) | A collection of Tellaria objects, such as the change set an agency sends after an event. Includes the rule that current ownership shares of a BAUnit add up to 1. |
| [`profiles.tellaria.group-party`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.group-party) | [`party.group-party`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.party.group-party) | Group parties are held by the Registry. Every version records when it began and states its version URI. |
| [`profiles.tellaria.legal-space-building-unit`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.legal-space-building-unit) | [`spatial-unit.legal-space-building-unit`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.spatial-unit.legal-space-building-unit) | Apartments are held by the Cadastre. Every version records when it began and states its version URI. |
| [`profiles.tellaria.legal-space-parcel`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.legal-space-parcel) | [`spatial-unit.legal-space-parcel`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.spatial-unit.legal-space-parcel) | Parcels are held by the Cadastre. Every version records when it began and states its version URI. |
| [`profiles.tellaria.mortgage`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.mortgage) | [`administrative.mortgage`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.administrative.mortgage) | Mortgages are held by the Registry; amounts are in euro. Every version records when it began and states its version URI. |
| [`profiles.tellaria.party`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.party) | [`party.party`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.party.party) | Parties are held by the Registry. External identifiers must be pseudonymous identifiers of the Base registers; national identification numbers are not allowed. Every version records when it began and states its version URI. |
| [`profiles.tellaria.responsibility`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.responsibility) | [`administrative.responsibility`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.administrative.responsibility) | Responsibilities are held by the Registry. Every version records when it began and states its version URI. |
| [`profiles.tellaria.restriction`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.restriction) | [`administrative.restriction`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.administrative.restriction) | Private-law restrictions are held by the Registry, public-law restrictions by the Municipality. Every version records when it began and states its version URI. |
| [`profiles.tellaria.right`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.right) | [`administrative.right`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.administrative.right) | Rights are held by the Registry. Every version records when it began and states its version URI. |
| [`profiles.tellaria.spatial-source`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.spatial-source) | [`survey.spatial-source`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.survey.spatial-source) | Spatial sources are held by the Cadastre. |
| [`profiles.tellaria.spatial-unit`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.profiles.tellaria.spatial-unit) | [`spatial-unit.spatial-unit`](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/bblock/ogc.ladm.swg.spatial-unit.spatial-unit) | Spatial units are held by the Cadastre, zones of public-law restrictions by the Municipality. Every version records when it began and states its version URI. |
<!-- deps:profile:end -->

To write your own:

1. **Start a repository for the profile** from the
   [OGC Building Blocks template](https://github.com/opengeospatial/bblock-template), and import this register
   in its `bblocks-config.yaml`:

   ```yaml
   imports:
     - default
     - https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
   ```

   The generic blocks can then be referred to by identifier, such as `bblocks://ogc.ladm.swg.administrative.right`.
2. **Add one block per class you constrain**, with `isProfileOf` set to the generic block in its `bblock.json`.
   Its `schema.yaml` takes the generic schema and adds your rules. Tellaria's rights must have a Registry
   identifier, a version URI and a begin date:

   ```yaml
   allOf:
   - $ref: bblocks://ogc.ladm.swg.administrative.right
   - type: object
     properties:
       id:
         type: string
         pattern: ^https://id\.registry\.tellaria\.example/rrr/
       properties:
         type: object
         required:
         - beginLifespanVersion
       versionId:
         type: string
         pattern: ^https://id\.registry\.tellaria\.example/rrr/
     required:
     - versionId
   ```

   Copy the `semantic-uplift.yaml` of the generic block unchanged, so your data becomes the same RDF.
3. **Add your national code values** as a SKOS vocabulary block. Each national scheme is derived
   (`prov:wasDerivedFrom`) from the generic scheme, and each national value points to the generic value it
   refines, so data using national codes can still be read with the generic code lists:

   ```turtle
   <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> a skos:Concept ;
       skos:prefLabel "apartment right"@en, "droit d'appartement"@fr ;
       skos:inScheme <https://defs.tellaria.example/codelist/LA_RightType> ;
       skos:broader <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> .
   ```

4. **Write rules across objects as SHACL** on a profile of the feature collection. Tellaria's
   `OwnershipSharesShape` checks that current ownership shares add up to 1. A rule that only a complete dataset can
   meet goes on a separate dataset profile, so that change sets are not held to it: Tellaria's dataset block checks
   that every current BAUnit has at least one current RRR.
5. **Add a failing test for every rule**: a file in the block's `tests/` folder whose name ends in `-fail.json`.
   The build passes only if that file is rejected, which proves the rule works.

Every push then validates the profile's examples and tests, publishes its own viewer and report, and lists its
dependencies on this register.

## Contribute to this register

Changes are made by pull request to
[TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks).
Every push to `master` runs the OGC postprocessor in GitHub Actions, which validates all blocks and publishes the
register to GitHub Pages.

- Block sources are in `_sources`; the file layout of a block is described in the
  [OGC documentation](https://ogcincubator.github.io/bblocks-docs/create/).
- `build/` is written by the postprocessor. Never edit it by hand.
- A local build (`build.sh`) and the local viewer need Docker. They are optional: the GitHub build does the same.
- The dependency diagrams in the README and in this guide are redrawn from `build/register.json` after every build,
  by the `dependency-diagrams` job of the GitHub workflow. Edit the text around them, not the diagrams: the text
  between the `deps:` markers is replaced on every build. Pull after each push to get the updated files.

### What is where

| Path | What it holds | Who writes it |
| --- | --- | --- |
| `_sources/` | The blocks, one folder each, grouped as `core`, `party`, `administrative`, `spatial-unit`, `survey`, `vocabulary` and `exchange`; `profiles/tellaria` is the Tellaria profile. A class block has `bblock.json`, `schema.yaml`, `semantic-uplift.yaml`, `description.md`, `examples.yaml` and, where needed, `shapes.shacl` and `tests/` | by hand |
| `bblocks-config.yaml` | Name, description and identifier prefix of the register, and the registers it imports | by hand |
| `def/` | The provisional namespace: a page and a Turtle file for the Part 1 terms, the Part 2 terms and each code list, served as they are by GitHub Pages | by hand |
| `scenario/tellaria/` | The worked example: each agency's data at baseline and after each event (`snapshots/`), and the change sets and change events of each event (`events/E1` to `E6`) | by hand |
| `implementation/postgis/` | The PostGIS example: SQL per agency, the baseline and the events (`sql/`), the round-trip test (`test/`) and the queries for a demo (`demo/`) | by hand; tested by the `postgis-example` workflow |
| `implementation/filegdb/` | The file geodatabase example: the mapping to geodatabase tables (`mapping.py`), the geodatabase access (`store.py`) and the round-trip test (`run.py`) | by hand; tested by the `filegdb-example` workflow |
| `implementation/services/` | Data services for the three agencies over the PostGIS example (`server.py`), and the app (`app/index.html`) | by hand |
| `workflows/` | The six events as BPMN 2.0 files (`bpmn/`), and a README with Mermaid views and life cycles | by hand |
| `tools/` | `check_json.py` (check a file against a block) and `dependency_graph.py` (draw the dependency diagrams) | by hand |
| `README.md`, `USAGE.md` | What the register is for, and this guide | by hand, except the diagrams between the `deps:` markers |
| `build/` | Annotated schemas and contexts, test results, the register in JSON and RDF | the OGC postprocessor, on every push; never edit |
| `.github/workflows/` | `process-bblocks.yml` (the OGC build, then the diagrams), `pr-check.yml` (checks pull requests), `postgis-example.yml` and `filegdb-example.yml` (the two implementation tests) | by hand |
| `build.sh`, `build-devel.sh`, `view.sh`, `create-clean-pr.sh`, `SECURITY.md` | Local build and viewer with Docker, and helpers | from the OGC template |

The scenario appears in several places, which must agree. A change to the Tellaria data is made in each of them:

- `scenario/tellaria/` (the datasets);
- the examples of the Tellaria blocks: `_sources/profiles/tellaria/*/examples.yaml`, the copies of the change sets in
  `_sources/profiles/tellaria/feature-collection/examples/` and of the datasets in `_sources/profiles/tellaria/dataset/examples/`;
- `implementation/postgis/sql/05-baseline.sql` and `sql/events/`, which the PostGIS test compares with the datasets
  (the file geodatabase test reads the datasets and change sets directly, so it follows them);
- `workflows/`, where the recording steps name the objects each event creates and ends.

The GitHub build catches examples that no longer validate, and the PostGIS test catches SQL that no longer matches
the datasets. Neither notices a change made consistently in the wrong way, so a second reader helps.
