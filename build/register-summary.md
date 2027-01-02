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

### `ogc.ladm.swg.exchange.change-event` — LADM change event

**Type:** schema

A notification that a steward has started or ended versions of LADM objects, as a CloudEvents 1.0 event. Receivers read the new versions from the steward; the event carries no copy of the data.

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

### `ogc.ladm.swg.survey.spatial-source` — LADM LA_SpatialSource

**Type:** schema

A source with spatial content, such as a survey (ISO 19152-2 LA_SpatialSource), with its LA_SpatialSourceType.

### `ogc.ladm.swg.profiles.tellaria.baunit` — Tellaria LA_BAUnit

**Type:** schema

Tellaria profile of LA_BAUnit. BAUnits are held by the Registry, or by the Municipality for public-law zones. A BAUnit refers to a specific version of each of its spatial units, because the reference is legal evidence; when one of them gets a new version, the Registry records a new version of the BAUnit. Every version records when it began and states its version URI.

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

### `ogc.ladm.swg.profiles.tellaria.party` — Tellaria LA_Party

**Type:** schema

Tellaria profile of LA_Party. Parties are held by the Registry. External identifiers must be pseudonymous identifiers of the Base registers; national identification numbers are not allowed. Every version records when it began and states its version URI.

### `ogc.ladm.swg.profiles.tellaria.spatial-unit` — Tellaria LA_SpatialUnit

**Type:** schema

Tellaria profile of LA_SpatialUnit. Spatial units are held by the Cadastre, zones of public-law restrictions by the Municipality. Every version records when it began and states its version URI.

### `ogc.ladm.swg.spatial-unit.legal-space-building-unit` — LADM LA_LegalSpaceBuildingUnit

**Type:** schema

The legal space of a building unit, such as an apartment (ISO 19152-2 LA_LegalSpaceBuildingUnit), linked to the physical building unit held elsewhere.

### `ogc.ladm.swg.spatial-unit.legal-space-parcel` — LADM LA_LegalSpaceParcel

**Type:** schema

A parcel (ISO 19152-2 LA_LegalSpaceParcel): a spatial unit with its parcel use types.

### `ogc.ladm.swg.profiles.tellaria.administrative-source` — Tellaria LA_AdministrativeSource

**Type:** schema

Tellaria profile of LA_AdministrativeSource. Deeds are held by the Registry; permits and decisions by the Municipality.

### `ogc.ladm.swg.profiles.tellaria.spatial-source` — Tellaria LA_SpatialSource

**Type:** schema

Tellaria profile of LA_SpatialSource. Spatial sources are held by the Cadastre.

### `ogc.ladm.swg.profiles.tellaria.responsibility` — Tellaria LA_Responsibility

**Type:** schema

Tellaria profile of LA_Responsibility. Responsibilities are held by the Registry. Every version records when it began and states its version URI.

### `ogc.ladm.swg.administrative.mortgage` — LADM LA_Mortgage

**Type:** schema

A mortgage (ISO 19152-2 LA_Mortgage): a restriction with amount, interest rate, ranking and mortgage type, linked to the rights it encumbers.

### `ogc.ladm.swg.profiles.tellaria.restriction` — Tellaria LA_Restriction

**Type:** schema

Tellaria profile of LA_Restriction. Private-law restrictions are held by the Registry, public-law restrictions by the Municipality. Every version records when it began and states its version URI.

### `ogc.ladm.swg.profiles.tellaria.right` — Tellaria LA_Right

**Type:** schema

Tellaria profile of LA_Right. Rights are held by the Registry. Every version records when it began and states its version URI.

### `ogc.ladm.swg.profiles.tellaria.group-party` — Tellaria LA_GroupParty

**Type:** schema

Tellaria profile of LA_GroupParty. Group parties are held by the Registry. Every version records when it began and states its version URI.

### `ogc.ladm.swg.profiles.tellaria.legal-space-building-unit` — Tellaria LA_LegalSpaceBuildingUnit

**Type:** schema

Tellaria profile of LA_LegalSpaceBuildingUnit. Apartments are held by the Cadastre. Every version records when it began and states its version URI.

### `ogc.ladm.swg.profiles.tellaria.legal-space-parcel` — Tellaria LA_LegalSpaceParcel

**Type:** schema

Tellaria profile of LA_LegalSpaceParcel. Parcels are held by the Cadastre. Every version records when it began and states its version URI.

### `ogc.ladm.swg.exchange.feature-collection` — LADM feature collection

**Type:** schema

A collection of LADM features of mixed classes, as published by one steward or exchanged as a change set.

### `ogc.ladm.swg.profiles.tellaria.mortgage` — Tellaria LA_Mortgage

**Type:** schema

Tellaria profile of LA_Mortgage. Mortgages are held by the Registry; amounts are in euro. Every version records when it began and states its version URI.

### `ogc.ladm.swg.profiles.tellaria.feature-collection` — Tellaria feature collection

**Type:** schema

A collection of Tellaria objects, such as the change set an agency sends after an event. Includes the rule that current ownership shares of a BAUnit add up to 1.

### `ogc.ladm.swg.profiles.tellaria.dataset` — Tellaria dataset

**Type:** schema

Everything one Tellaria agency publishes, with all versions. Adds the rule that every current BAUnit has at least one current RRR, which only a complete dataset can satisfy.

