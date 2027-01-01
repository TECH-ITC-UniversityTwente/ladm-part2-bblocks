# LADM Part 2 (ISO 19152-2) Building Blocks

Implementation building blocks for ISO 19152-2:2025 Land Administration Domain Model (LADM), Part 2: Land registration,
developed as input to LADM Part 6 (Implementation aspects) in the OGC LADM Standards Working Group.


JSON encodings with JSON-LD contexts, SHACL rules and examples for the land registration classes of LADM Part 2,
plus a profile for a fictional multi-agency jurisdiction (Tellaria) used as a shared worked example.
The blocks define how land registration data is exchanged between and within organisations, not how systems store it.
The examples are informative, not normative. Work in progress.


## Building Blocks

### `ogc.ladm.swg.core.datatypes` — LADM data types

**Type:** datatype

Data types shared by the LADM blocks: Oid, Fraction, code values, object references, area, volume and currency values.

### `ogc.ladm.swg.vocabulary.codelists` — LADM code lists (provisional)

**Type:** model

The ISO 19152-1 and ISO 19152-2 code lists used by the land registration blocks, as SKOS concept schemes. Provisional terms of the OGC LADM SWG, published in this register until the DWG and SWG decide on a permanent namespace. Definitions come from the UML model of ISO 19152-1 and ISO 19152-2.

### `ogc.ladm.swg.profiles.tellaria.codelists` — Tellaria code list extensions

**Type:** model

National extensions of the LADM code lists for Tellaria, the fictional jurisdiction of the worked example, in English and French. Each national scheme is derived from a generic LADM scheme; each concept is narrower than, matches, or extends a generic value.

### `ogc.ladm.swg.vocabulary.part1` — LADM Part 1 terms (provisional)

**Type:** model

OWL classes and properties for the ISO 19152-1:2024 terms used by the land registration blocks, with SHACL shapes that check code values and the shares of group party members. Provisional terms of the OGC LADM SWG, published in this register until the DWG and SWG decide on a permanent namespace. Definitions come from the UML model of ISO 19152-1 and ISO 19152-2.

### `ogc.ladm.swg.core.versioned-object` — LADM VersionedObject

**Type:** schema

Version history of every LADM object: system and real-world lifespans, the sources that start and end each version, and lineage.

### `ogc.ladm.swg.vocabulary.part2` — LADM Part 2 terms (provisional)

**Type:** model

OWL classes and properties for the ISO 19152-2:2025 terms used by the land registration blocks, with SHACL shapes that check code values. Provisional terms of the OGC LADM SWG, published in this register until the DWG and SWG decide on a permanent namespace. Definitions come from the UML model of ISO 19152-1 and ISO 19152-2.

### `ogc.ladm.swg.core.source` — LADM LA_Source

**Type:** schema

Base for administrative and spatial sources (ISO 19152-1 LA_Source). Not a VersionedObject: a source documents changes and is not versioned itself.

### `ogc.ladm.swg.administrative.baunit` — LADM LA_BAUnit

**Type:** schema

Basic administrative unit (ISO 19152-1 LA_BAUnit): the unit to which rights, restrictions and responsibilities apply, linked to its spatial units.

### `ogc.ladm.swg.administrative.rrr` — LADM LA_RRR

**Type:** schema

Abstract base for rights, restrictions and responsibilities (ISO 19152-1 LA_RRR): links a party to a BAUnit through one or more administrative sources.

### `ogc.ladm.swg.party.party` — LADM LA_Party

**Type:** schema

A person, organisation or BAUnit that plays a role in land administration (ISO 19152-1 LA_Party), encoded as a JSON-FG feature without geometry.

### `ogc.ladm.swg.spatial-unit.spatial-unit` — LADM LA_SpatialUnit

**Type:** schema

A spatial unit (ISO 19152-1 LA_SpatialUnit) as a JSON-FG feature: the geometry goes in 'place' (any CRS) and optionally in 'geometry' (WGS 84).

### `ogc.ladm.swg.administrative.administrative-source` — LADM LA_AdministrativeSource

**Type:** schema

A document with administrative content, such as a deed (ISO 19152-1 LA_AdministrativeSource), with its type and conveyancers.

### `ogc.ladm.swg.administrative.responsibility` — LADM LA_Responsibility

**Type:** schema

A responsibility (ISO 19152-1 LA_Responsibility), such as a maintenance duty, with its LA_ResponsibilityType.

### `ogc.ladm.swg.administrative.restriction` — LADM LA_Restriction

**Type:** schema

A restriction (ISO 19152-1 LA_Restriction), such as a servitude, with its LA_RestrictionType.

### `ogc.ladm.swg.administrative.right` — LADM LA_Right

**Type:** schema

A right (ISO 19152-1 LA_Right), such as ownership, with its LA_RightType.

### `ogc.ladm.swg.party.group-party` — LADM LA_GroupParty

**Type:** schema

A group of parties with a shared interest, such as a couple or an association (ISO 19152-1 LA_GroupParty), with the members and their shares (LA_PartyMember).

### `ogc.ladm.swg.spatial-unit.legal-space-building-unit` — LADM LA_LegalSpaceBuildingUnit

**Type:** schema

The legal space of a building unit, such as an apartment (ISO 19152-2 LA_LegalSpaceBuildingUnit), linked to the physical building unit held elsewhere.

### `ogc.ladm.swg.spatial-unit.legal-space-parcel` — LADM LA_LegalSpaceParcel

**Type:** schema

A parcel (ISO 19152-2 LA_LegalSpaceParcel): a spatial unit with its parcel use types.

### `ogc.ladm.swg.administrative.mortgage` — LADM LA_Mortgage

**Type:** schema

A mortgage (ISO 19152-2 LA_Mortgage): a restriction with amount, interest rate, ranking and mortgage type, linked to the rights it encumbers.

