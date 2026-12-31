
# LADM data types (Datatype)

`ogc.ladm.swg.core.datatypes` *v0.1*

Data types shared by the LADM blocks: Oid, Fraction, code values, object references, area, volume and currency values.

[*Status*](http://www.opengis.net/def/status): Under development

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM data types
description: Encodings of the ISO 19152-1 data types used by the land registration
  blocks.
$defs:
  Oid:
    type: object
    description: 'ISO 19152-1 Oid: object identifier made of a namespace and a local
      identifier.'
    required:
    - namespace
    - localId
    properties:
      namespace:
        type: string
      localId:
        type: string
  Fraction:
    type: object
    description: ISO 19152-1 Fraction, used for shares.
    required:
    - numerator
    - denominator
    properties:
      numerator:
        type: integer
        minimum: 0
      denominator:
        type: integer
        minimum: 1
  CodeValue:
    type: string
    format: uri
    description: A code list value, given as the URI of a SKOS concept. Labels are
      not sent with the data.
  Ref:
    type: string
    format: uri
    description: Reference to another LADM object by URI. May be a version URI ({URI}/v/{n})
      where the reference is legal evidence.
  DateTime:
    type: string
    format: date-time
  AreaValue:
    type: object
    description: ISO 19152-1 LA_AreaValue. areaSize in square metres.
    required:
    - areaSize
    - type
    properties:
      areaSize:
        type: number
        minimum: 0
      type:
        $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
  VolumeValue:
    type: object
    description: ISO 19152-1 LA_VolumeValue. volumeSize in cubic metres.
    required:
    - volumeSize
    - type
    properties:
      volumeSize:
        type: number
        minimum: 0
      type:
        $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
  Currency:
    type: object
    description: Monetary amount with an ISO 4217 currency code.
    required:
    - value
    - currency
    properties:
      value:
        type: number
        minimum: 0
      currency:
        type: string
        pattern: ^[A-Z]{3}$
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.core.datatypes
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-31'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/core/datatypes`

