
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

**Versions and identifiers.** A feature's `id` is the URI of the object; every version of it has the same `id`.
Each version also has a version URI, `{id}/v/{n}`, numbered from 1, which the feature gives in the top-level
member `versionId` (an implementation extension, not in ISO 19152-1). References that are legal evidence point to
a version URI. In RDF the version URI identifies the version, and `dct:isVersionOf` links it to the object, so two
versions of one object stay two resources with their own lifespans instead of merging into one.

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
x-jsonld-extra-terms:
  VersionedObject: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject
  VersionedObject.beginLifespanVersion:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.beginLifespanVersion
    x-jsonld-type: http://www.w3.org/2001/XMLSchema#dateTime
  VersionedObject.endLifespanVersion:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.endLifespanVersion
    x-jsonld-type: http://www.w3.org/2001/XMLSchema#dateTime
  VersionedObject.beginRealWorldLifespanVersion:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.beginRealWorldLifespanVersion
    x-jsonld-type: http://www.w3.org/2001/XMLSchema#dateTime
  VersionedObject.endRealWorldLifespanVersion:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.endRealWorldLifespanVersion
    x-jsonld-type: http://www.w3.org/2001/XMLSchema#dateTime
  VersionedObject.quality: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.quality
  VersionedObject.beginEvent:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.beginEvent
    x-jsonld-type: '@id'
  VersionedObject.endEvent:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.endEvent
    x-jsonld-type: '@id'
  VersionedObject.source: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#VersionedObject.source
  VersionedObject.derivedFrom:
    x-jsonld-id: http://www.w3.org/ns/prov#wasDerivedFrom
    x-jsonld-type: '@id'
x-jsonld-prefixes:
  part1: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#
  xsd: http://www.w3.org/2001/XMLSchema#
  prov: http://www.w3.org/ns/prov#
  part2: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#
  rdf: http://www.w3.org/1999/02/22-rdf-syntax-ns#
  schema: https://schema.org/
  dct: http://purl.org/dc/terms/
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.core.versioned-object
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "VersionedObject": "part1:VersionedObject",
    "VersionedObject.beginLifespanVersion": {
      "@id": "part1:VersionedObject.beginLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "VersionedObject.endLifespanVersion": {
      "@id": "part1:VersionedObject.endLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "VersionedObject.beginRealWorldLifespanVersion": {
      "@id": "part1:VersionedObject.beginRealWorldLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "VersionedObject.endRealWorldLifespanVersion": {
      "@id": "part1:VersionedObject.endRealWorldLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "VersionedObject.quality": "part1:VersionedObject.quality",
    "VersionedObject.beginEvent": {
      "@id": "part1:VersionedObject.beginEvent",
      "@type": "@id"
    },
    "VersionedObject.endEvent": {
      "@id": "part1:VersionedObject.endEvent",
      "@type": "@id"
    },
    "VersionedObject.source": "part1:VersionedObject.source",
    "VersionedObject.derivedFrom": {
      "@id": "prov:wasDerivedFrom",
      "@type": "@id"
    },
    "part1": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "prov": "http://www.w3.org/ns/prov#",
    "part2": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "schema": "https://schema.org/",
    "dct": "http://purl.org/dc/terms/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/core/versioned-object`

