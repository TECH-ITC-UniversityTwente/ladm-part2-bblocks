
# LADM feature collection (Schema)

`ogc.ladm.swg.exchange.feature-collection` *v0.1*

A collection of LADM features of mixed classes, as published by one steward or exchanged as a change set.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

A JSON-FG style feature collection whose features are LADM objects of any class. A steward uses it to
publish its data, and to send a **change set**: the versions that one event started or ended. A version
that ended carries `endLifespanVersion` and `endEvent`; a new object or version carries `beginEvent`.

### Semantic uplift

The JSON-FG context maps the member name `type` to `@type`. Several LADM classes have an attribute
called `type`, and some names (`type`, `source`, `name`, `unit`, `quality`, and `party` and `share` of
group members) mean different things in different classes. A `jq` step in `semantic-uplift.yaml`
therefore qualifies these names by their UML owner class inside `properties` (for example `type` of an
LA_Right becomes `LA_Right.type`) before the JSON-LD context is applied. This lets one context serve
collections that mix parties, BAUnits, RRRs and sources. Area and volume values use `areaType` and
`volumeType`. Clients that turn this JSON into RDF must run the
same step; it is published with the block.

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM feature collection
type: object
required:
- type
- features
properties:
  type:
    const: FeatureCollection
  coordRefSys:
    type: string
  features:
    type: array
    items:
      anyOf:
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/group-party/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/baunit/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/right/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/restriction/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/mortgage/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/responsibility/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/administrative-source/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/survey/spatial-source/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/spatial-unit/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-parcel/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-building-unit/schema.yaml
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.exchange.feature-collection
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-01'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/exchange/feature-collection/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/exchange/feature-collection/schema.yaml)


# JSON-LD Context

```jsonld
{
  "@context": {
    "Feature": "geojson:Feature",
    "FeatureCollection": "geojson:FeatureCollection",
    "GeometryCollection": "geojson:GeometryCollection",
    "LineString": "geojson:LineString",
    "MultiLineString": "geojson:MultiLineString",
    "MultiPoint": "geojson:MultiPoint",
    "MultiPolygon": "geojson:MultiPolygon",
    "Point": "geojson:Point",
    "Polygon": "geojson:Polygon",
    "features": {
      "@container": "@set",
      "@id": "geojson:features"
    },
    "properties": "@nest",
    "Polyhedron": "geojson:Polyhedron",
    "MultiPolyhedron": "geojson:MultiPolyhedron",
    "Prism": {
      "@id": "geojson:Prism",
      "@context": {
        "base": "geojson:prismBase",
        "lower": "geojson:prismLower",
        "upper": "geojson:prismUpper"
      }
    },
    "MultiPrism": {
      "@id": "geojson:MultiPrism",
      "@context": {
        "prisms": "geojson:prisms"
      }
    },
    "bbox": {
      "@container": "@list",
      "@id": "geojson:bbox"
    },
    "coordinates": {
      "@container": "@list",
      "@id": "geojson:coordinates"
    },
    "geometries": {
      "@id": "geojson:geometry",
      "@container": "@list"
    },
    "LA_Party": "part1:LA_Party",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "LA_Party.type": {
      "@id": "part1:LA_Party.type",
      "@type": "@id"
    },
    "LA_Party.name": "part1:LA_Party.name",
    "LA_Party.unit": {
      "@id": "part1:LA_Party.unit",
      "@type": "@id"
    },
    "VersionedObject.quality": "part1:VersionedObject.quality",
    "VersionedObject": "part1:VersionedObject",
    "LA_GroupParty": "part1:LA_GroupParty",
    "numerator": "part1:Fraction.numerator",
    "denominator": "part1:Fraction.denominator",
    "LA_PartyMember.party": {
      "@id": "part1:LA_PartyMember.party",
      "@type": "@id"
    },
    "LA_PartyMember.share": "part1:LA_PartyMember.share",
    "LA_BAUnit": "part1:LA_BAUnit",
    "LA_BAUnit.type": {
      "@id": "part1:LA_BAUnit.type",
      "@type": "@id"
    },
    "LA_BAUnit.name": "part1:LA_BAUnit.name",
    "LA_BAUnit.source": {
      "@id": "part1:LA_BAUnit.source",
      "@type": "@id"
    },
    "LA_RRR": "part1:LA_RRR",
    "LA_RRR.unit": {
      "@id": "part1:LA_RRR.unit",
      "@type": "@id"
    },
    "LA_RRR.source": {
      "@id": "part1:LA_RRR.source",
      "@type": "@id"
    },
    "LA_Right": "part1:LA_Right",
    "LA_Right.type": {
      "@id": "part1:LA_Right.type",
      "@type": "@id"
    },
    "LA_Restriction": "part1:LA_Restriction",
    "LA_Restriction.type": {
      "@id": "part1:LA_Restriction.type",
      "@type": "@id"
    },
    "LA_Mortgage": "part2:LA_Mortgage",
    "value": "rdf:value",
    "currency": "schema:currency",
    "LA_Responsibility": "part1:LA_Responsibility",
    "LA_Responsibility.type": {
      "@id": "part1:LA_Responsibility.type",
      "@type": "@id"
    },
    "LA_Source": "part1:LA_Source",
    "LA_Source.quality": "part1:LA_Source.quality",
    "LA_Source.source": "part1:LA_Source.source",
    "LA_AdministrativeSource": "part1:LA_AdministrativeSource",
    "LA_AdministrativeSource.type": {
      "@id": "part1:LA_AdministrativeSource.type",
      "@type": "@id"
    },
    "LA_SpatialSource": "part2:LA_SpatialSource",
    "LA_SpatialSource.type": {
      "@id": "part2:LA_SpatialSource.type",
      "@type": "@id"
    },
    "LA_SpatialUnit": "part1:LA_SpatialUnit",
    "areaSize": "part1:LA_AreaValue.areaSize",
    "areaType": {
      "@id": "part1:LA_AreaValue.type",
      "@type": "@id"
    },
    "volumeSize": "part1:LA_VolumeValue.volumeSize",
    "volumeType": {
      "@id": "part1:LA_VolumeValue.type",
      "@type": "@id"
    },
    "LA_LegalSpaceParcel": "part2:LA_LegalSpaceParcel",
    "LA_LegalSpaceParcel.type": {
      "@id": "part2:LA_LegalSpaceParcel.type",
      "@type": "@id"
    },
    "LA_LegalSpaceBuildingUnit": "part2:LA_LegalSpaceBuildingUnit",
    "LA_LegalSpaceBuildingUnit.type": {
      "@id": "part2:LA_LegalSpaceBuildingUnit.type",
      "@type": "@id"
    },
    "geojson": "https://purl.org/geojson/vocab#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "oa": "http://www.w3.org/ns/oa#",
    "dct": "http://purl.org/dc/terms/",
    "owlTime": "http://www.w3.org/2006/time#",
    "time": "http://www.w3.org/2006/time#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "part1": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#",
    "part2": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#",
    "prov": "http://www.w3.org/ns/prov#",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "schema": "https://schema.org/",
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/exchange/feature-collection/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/exchange/feature-collection`

