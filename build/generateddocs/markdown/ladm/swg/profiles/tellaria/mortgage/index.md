
# Tellaria LA_Mortgage (Schema)

`ogc.ladm.swg.profiles.tellaria.mortgage` *v0.1*

Tellaria profile of LA_Mortgage. Mortgages are held by the Registry; amounts are in euro. Every version records when it began.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Profile of `ogc.ladm.swg.administrative.mortgage` for Tellaria, the fictional jurisdiction of the worked example.

- Mortgages are held by the Registry; amounts are in euro.
- Every version records `beginLifespanVersion`.
- Code values may come from the generic LADM code lists or from the Tellaria extensions.

## Examples

### LA_Mortgage R-0003 from the Tellaria scenario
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
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
    "amount": {
      "value": 240000,
      "currency": "EUR"
    },
    "interestRate": 2.9,
    "ranking": 1,
    "mortgageType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment",
    "right": [
      "https://id.registry.tellaria.example/rrr/R-0002"
    ],
    "party": "https://id.registry.tellaria.example/party/P-04",
    "unit": "https://id.registry.tellaria.example/baunit/B-102",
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
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/mortgage/context.jsonld",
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
    "amount": {
      "value": 240000,
      "currency": "EUR"
    },
    "interestRate": 2.9,
    "ranking": 1,
    "mortgageType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment",
    "right": [
      "https://id.registry.tellaria.example/rrr/R-0002"
    ],
    "party": "https://id.registry.tellaria.example/party/P-04",
    "beginLifespanVersion": "2018-06-12T09:30:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
    "LA_RRR.source": [
      "https://id.registry.tellaria.example/source/M-2018-0234"
    ],
    "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
    "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102"
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0003> a geojson:Feature,
        part2:LA_Mortgage ;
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
title: Tellaria LA_Mortgage
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/mortgage/schema.yaml
- type: object
  properties:
    id:
      type: string
      pattern: ^https://id\.registry\.tellaria\.example/rrr/
    properties:
      type: object
      required:
      - beginLifespanVersion
      properties:
        amount:
          properties:
            currency:
              const: EUR
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.profiles.tellaria.mortgage
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-01'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/mortgage/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/mortgage/schema.yaml)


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
    "LA_Mortgage": "part2:LA_Mortgage",
    "value": "rdf:value",
    "currency": "schema:currency",
    "VersionedObject.quality": "part1:VersionedObject.quality",
    "VersionedObject": "part1:VersionedObject",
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
    "beginLifespanVersion": {
      "@id": "part1:VersionedObject.beginLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "endLifespanVersion": {
      "@id": "part1:VersionedObject.endLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "beginRealWorldLifespanVersion": {
      "@id": "part1:VersionedObject.beginRealWorldLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "endRealWorldLifespanVersion": {
      "@id": "part1:VersionedObject.endRealWorldLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "responsibleParty": "part1:VersionedObject.source",
    "beginEvent": {
      "@id": "part1:VersionedObject.beginEvent",
      "@type": "@id"
    },
    "endEvent": {
      "@id": "part1:VersionedObject.endEvent",
      "@type": "@id"
    },
    "derivedFrom": {
      "@id": "prov:wasDerivedFrom",
      "@type": "@id"
    },
    "rID": "part1:LA_RRR.rID",
    "description": "part1:LA_RRR.description",
    "share": "part1:LA_RRR.share",
    "shareCheck": "part1:LA_RRR.shareCheck",
    "timeSpec": "part1:LA_RRR.timeSpec",
    "party": {
      "@id": "part1:LA_RRR.party",
      "@type": "@id"
    },
    "partyRequired": "part1:LA_Restriction.partyRequired",
    "amount": "part2:LA_Mortgage.amount",
    "interestRate": "part2:LA_Mortgage.interestRate",
    "ranking": "part2:LA_Mortgage.ranking",
    "mortgageType": {
      "@id": "part2:LA_Mortgage.type",
      "@type": "@id"
    },
    "right": {
      "@id": "part2:LA_Mortgage.right",
      "@type": "@id"
    },
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/mortgage/context.jsonld)

## Sources

* [LADM Part 2 implementation example: scenario (Tellaria)](https://claude.ai/artifact/YFHrcWtScrNWtWETrVvL6E)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/profiles/tellaria/mortgage`

