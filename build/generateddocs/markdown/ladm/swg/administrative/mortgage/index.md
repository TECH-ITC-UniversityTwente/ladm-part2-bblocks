
# LADM LA_Mortgage (Schema)

`ogc.ladm.swg.administrative.mortgage` *v0.1*

A mortgage (ISO 19152-2 LA_Mortgage): a restriction with amount, interest rate, ranking and mortgage type, linked to the rights it encumbers.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

LA_Mortgage is defined in ISO 19152-2 as a specialisation of LA_Restriction. Its attribute `type`
(LA_MortgageType) is encoded as `mortgageType`, because `type` already holds the LA_RestrictionType value
inherited from LA_Restriction.

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version. Each
version states its own version URI in `versionId`.
Code values are concept URIs; labels are looked up from the code list.

### Semantic uplift

Before the JSON-LD context is applied, a `jq` step in `semantic-uplift.yaml` replaces every LADM property
name inside `properties` by its name qualified with the UML owner class (for example `share` of an LA_Right
becomes `LA_RRR.share`, `type` becomes `LA_Right.type`), and turns `id`, `type` and `featureType` into
`@id` and `@type`. The JSON keeps the ISO 19152 names; only the RDF conversion sees the qualified ones.
This avoids two problems: JSON-FG maps `type` to `@type`, which clashes with the LADM attributes called
`type`; and names such as `source` or `unit` mean different things in different classes, which would
break one context for collections of mixed classes. Clients that turn this JSON into RDF must run the
same step; it is published with the block. Area and volume values use `areaType` and `volumeType`.

## Examples

### Mortgage on B-102 for Northbank (R-0003)
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Mortgage",
  "id": "https://id.registry.tellaria.example/rrr/R-0003",
  "versionId": "https://id.registry.tellaria.example/rrr/R-0003/v/1",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0003"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
    "amount": {
      "value": 240000,
      "currency": "EUR"
    },
    "interestRate": 2.9,
    "ranking": 1,
    "mortgageType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment",
    "party": "https://id.registry.tellaria.example/party/P-04",
    "unit": "https://id.registry.tellaria.example/baunit/B-102",
    "right": [
      "https://id.registry.tellaria.example/rrr/R-0002"
    ],
    "source": [
      "https://id.registry.tellaria.example/source/M-2018-0234"
    ],
    "beginLifespanVersion": "2018-06-12T09:30:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/mortgage/context.jsonld",
  "@id": "https://id.registry.tellaria.example/rrr/R-0003/v/1",
  "@type": [
    "Feature",
    "LA_Mortgage"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/rrr/R-0003"
  },
  "properties": {
    "LA_RRR.rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0003"
    },
    "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
    "LA_Mortgage.amount": {
      "value": 240000,
      "currency": "EUR"
    },
    "LA_Mortgage.interestRate": 2.9,
    "LA_Mortgage.ranking": 1,
    "LA_Mortgage.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment",
    "LA_RRR.party": "https://id.registry.tellaria.example/party/P-04",
    "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102",
    "LA_Mortgage.right": [
      "https://id.registry.tellaria.example/rrr/R-0002"
    ],
    "LA_RRR.source": [
      "https://id.registry.tellaria.example/source/M-2018-0234"
    ],
    "VersionedObject.beginLifespanVersion": "2018-06-12T09:30:00Z",
    "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0003/v/1> a geojson:Feature,
        part2:LA_Mortgage ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0003> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-04> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0003" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:30:00+00:00"^^xsd:dateTime ;
    part2:LA_Mortgage.amount [ rdf:value 240000 ;
            schema:currency "EUR" ] ;
    part2:LA_Mortgage.interestRate 2.9e+00 ;
    part2:LA_Mortgage.ranking 1 ;
    part2:LA_Mortgage.right <https://id.registry.tellaria.example/rrr/R-0002> ;
    part2:LA_Mortgage.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment> .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_Mortgage
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/restriction/schema.yaml
- type: object
  properties:
    featureType:
      const: LA_Mortgage
    properties:
      type: object
      properties:
        amount:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Currency
        interestRate:
          type: number
          minimum: 0
        ranking:
          type: integer
          minimum: 1
        mortgageType:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
          description: 'LA_MortgageType: linear, levelPayment or microcredit. Named
            ''type'' in ISO 19152-2; renamed because ''type'' already holds the LA_RestrictionType
            value.'
        right:
          type: array
          items:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
          description: 'Association mortgageRight: the rights the mortgage encumbers.'
x-jsonld-extra-terms:
  LA_Mortgage: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_Mortgage
  value: http://www.w3.org/1999/02/22-rdf-syntax-ns#value
  currency: https://schema.org/currency
  LA_Mortgage.amount: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_Mortgage.amount
  LA_Mortgage.interestRate: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_Mortgage.interestRate
  LA_Mortgage.ranking: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_Mortgage.ranking
  LA_Mortgage.right:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_Mortgage.right
    x-jsonld-type: '@id'
  LA_Mortgage.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_Mortgage.type
    x-jsonld-type: '@id'
x-jsonld-prefixes:
  part2: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#
  rdf: http://www.w3.org/1999/02/22-rdf-syntax-ns#
  schema: https://schema.org/
  part1: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#
  xsd: http://www.w3.org/2001/XMLSchema#
  prov: http://www.w3.org/ns/prov#
  dct: http://purl.org/dc/terms/
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.administrative.mortgage
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/mortgage/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/mortgage/schema.yaml)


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
    "type": "@type",
    "id": "@id",
    "properties": "@nest",
    "geometry": "geojson:geometry",
    "bbox": {
      "@container": "@list",
      "@id": "geojson:bbox"
    },
    "links": {
      "@context": {
        "href": {
          "@type": "@id",
          "@id": "oa:hasTarget"
        },
        "rel": {
          "@context": {
            "@base": "http://www.iana.org/assignments/relation/"
          },
          "@id": "http://www.iana.org/assignments/relation",
          "@type": "@id"
        },
        "type": "dct:type",
        "hreflang": "dct:language",
        "title": "rdfs:label",
        "length": "dct:extent"
      },
      "@id": "rdfs:seeAlso"
    },
    "featureType": "@type",
    "time": {
      "@context": {
        "date": {
          "@id": "owlTime:hasTime",
          "@type": "xsd:date"
        },
        "timestamp": {
          "@id": "owlTime:hasTime",
          "@type": "xsd:dateTime"
        },
        "interval": {
          "@id": "owlTime:hasTime",
          "@container": "@list"
        }
      },
      "@id": "dct:time"
    },
    "coordRefSys": "http://www.opengis.net/def/glossary/term/CoordinateReferenceSystemCRS",
    "place": "dct:spatial",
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
    "coordinates": {
      "@container": "@list",
      "@id": "geojson:coordinates"
    },
    "geometries": {
      "@id": "geojson:geometry",
      "@container": "@list"
    },
    "LA_RRR": "part1:LA_RRR",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "numerator": "part1:Fraction.numerator",
    "denominator": "part1:Fraction.denominator",
    "LA_RRR.rID": "part1:LA_RRR.rID",
    "LA_RRR.description": "part1:LA_RRR.description",
    "LA_RRR.share": "part1:LA_RRR.share",
    "LA_RRR.shareCheck": "part1:LA_RRR.shareCheck",
    "LA_RRR.timeSpec": "part1:LA_RRR.timeSpec",
    "LA_RRR.party": {
      "@id": "part1:LA_RRR.party",
      "@type": "@id"
    },
    "LA_RRR.unit": {
      "@id": "part1:LA_RRR.unit",
      "@type": "@id"
    },
    "LA_RRR.source": {
      "@id": "part1:LA_RRR.source",
      "@type": "@id"
    },
    "LA_Restriction": "part1:LA_Restriction",
    "LA_Restriction.type": {
      "@id": "part1:LA_Restriction.type",
      "@type": "@id"
    },
    "LA_Restriction.partyRequired": "part1:LA_Restriction.partyRequired",
    "LA_Mortgage": "part2:LA_Mortgage",
    "value": "rdf:value",
    "currency": "schema:currency",
    "LA_Mortgage.amount": "part2:LA_Mortgage.amount",
    "LA_Mortgage.interestRate": "part2:LA_Mortgage.interestRate",
    "LA_Mortgage.ranking": "part2:LA_Mortgage.ranking",
    "LA_Mortgage.right": {
      "@id": "part2:LA_Mortgage.right",
      "@type": "@id"
    },
    "LA_Mortgage.type": {
      "@id": "part2:LA_Mortgage.type",
      "@type": "@id"
    },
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
    "geojson": "https://purl.org/geojson/vocab#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "oa": "http://www.w3.org/ns/oa#",
    "dct": "http://purl.org/dc/terms/",
    "owlTime": "http://www.w3.org/2006/time#",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/mortgage/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/administrative/mortgage`

