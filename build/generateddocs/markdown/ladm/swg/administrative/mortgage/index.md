
# LADM LA_Mortgage (Schema)

`ogc.ladm.swg.administrative.mortgage` *v0.1*

A mortgage (ISO 19152-2 LA_Mortgage): a restriction with amount, interest rate, ranking and mortgage type, linked to the rights it encumbers.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

LA_Mortgage is defined in ISO 19152-2 as a specialisation of LA_Restriction. Its attribute `type`
(LA_MortgageType) is encoded as `mortgageType`, because `type` already holds the LA_RestrictionType value
inherited from LA_Restriction.

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version.
Code values are concept URIs; labels are looked up from the code list.

## Examples

### Mortgage on B-102 for Northbank (R-0003)
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Mortgage",
  "id": "https://id.registry.tellaria.example/rrr/R-0003",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0003"
    },
    "type": "https://defs.ladm.example/codelist/LA_RestrictionType/mortgage",
    "amount": {
      "value": 240000,
      "currency": "EUR"
    },
    "interestRate": 2.9,
    "ranking": 1,
    "mortgageType": "https://defs.ladm.example/codelist/LA_MortgageType/levelPayment",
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
  "type": "Feature",
  "featureType": "LA_Mortgage",
  "id": "https://id.registry.tellaria.example/rrr/R-0003",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0003"
    },
    "type": "https://defs.ladm.example/codelist/LA_RestrictionType/mortgage",
    "amount": {
      "value": 240000,
      "currency": "EUR"
    },
    "interestRate": 2.9,
    "ranking": 1,
    "mortgageType": "https://defs.ladm.example/codelist/LA_MortgageType/levelPayment",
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

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .

<https://id.registry.tellaria.example/rrr/R-0003> a <file:///github/workspace/LA_Mortgage>,
        <https://defs.ladm.example/codelist/LA_RestrictionType/mortgage>,
        geojson:Feature .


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
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.administrative.mortgage
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-31'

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
    "geojson": "https://purl.org/geojson/vocab#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "oa": "http://www.w3.org/ns/oa#",
    "dct": "http://purl.org/dc/terms/",
    "owlTime": "http://www.w3.org/2006/time#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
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

