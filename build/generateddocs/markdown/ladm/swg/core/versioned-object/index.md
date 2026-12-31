
# LADM VersionedObject (Schema)

`ogc.ladm.swg.core.versioned-object` *v0.1*

Version history of every LADM object: system and real-world lifespans, the sources that start and end each version, and lineage.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Every LADM class except LA_Source specialises VersionedObject. This block defines its properties for use
inside a feature's `properties` member.

- `beginEvent` and `endEvent` encode the associations *begin* and *end* (role *event*) between
VersionedObject and LA_Source in ISO 19152-1. A version that has ended must name the source that ended it.
- `responsibleParty` encodes the attribute `source` (CI_Responsibility) of VersionedObject. It is renamed
because `source` is also the role name of the associations from RRRs and BAUnits to their sources.
- `derivedFrom` is not part of ISO 19152-1. It records lineage across identifiers, for example from a
parent parcel to the parcels created by a subdivision. A correction that keeps the identifier is a new
version of the same object instead.

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM VersionedObject properties
description: Properties of ISO 19152-1 VersionedObject, used inside the 'properties'
  member of every versioned LADM feature.
type: object
required:
- beginEvent
properties:
  beginLifespanVersion:
    $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/DateTime
    description: Start of this version in the system.
  endLifespanVersion:
    $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/DateTime
    description: End of this version in the system; absent for the current version.
  beginRealWorldLifespanVersion:
    $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/DateTime
  endRealWorldLifespanVersion:
    $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/DateTime
  quality:
    type: array
    items:
      type: object
    description: ISO 19157 quality elements.
  responsibleParty:
    type: array
    items:
      type: object
    description: VersionedObject.source in ISO 19152-1 (ISO 19115 CI_Responsibility).
      Renamed because 'source' is also the role name of the associations to LA_Source
      (rrrSource, unitSource).
  beginEvent:
    $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
    description: The LA_Source that started this version (association 'begin', role
      'event', [1]).
  endEvent:
    $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
    description: The LA_Source that ended this version (association 'end', role 'event',
      [0..1]).
  derivedFrom:
    type: array
    items:
      $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
    description: 'Implementation extension, not in ISO 19152-1: the predecessor objects
      this object was derived from, for example the parent parcel of a subdivision
      (W3C PROV wasDerivedFrom).'
dependentRequired:
  endLifespanVersion:
  - endEvent
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.core.versioned-object
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-31'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/schema.yaml)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/core/versioned-object`

