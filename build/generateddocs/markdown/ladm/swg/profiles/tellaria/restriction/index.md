
# Tellaria LA_Restriction (Schema)

`ogc.ladm.swg.profiles.tellaria.restriction` *v0.1*

Tellaria profile of LA_Restriction. Private-law restrictions are held by the Registry, public-law restrictions by the Municipality. Every version records when it began and states its version URI.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Profile of `ogc.ladm.swg.administrative.restriction` for Tellaria, the fictional jurisdiction of the worked example.

- Private-law restrictions are held by the Registry, public-law restrictions by the Municipality.
- Every version records `beginLifespanVersion` and states its version URI in `versionId`.
- Code values may come from the generic LADM code lists or from the Tellaria extensions.

## Examples

### LA_Restriction R-0006 from the Tellaria scenario
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Restriction",
  "id": "https://id.registry.tellaria.example/rrr/R-0006",
  "versionId": "https://id.registry.tellaria.example/rrr/R-0006/v/1",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0006"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
    "description": "Right of way along the footpath to A-105",
    "partyRequired": true,
    "party": "https://id.registry.tellaria.example/party/P-15",
    "unit": "https://id.registry.tellaria.example/baunit/B-104",
    "source": [
      "https://id.registry.tellaria.example/source/D-2004-0118"
    ],
    "beginLifespanVersion": "2004-03-08T11:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/restriction/context.jsonld",
  "@id": "https://id.registry.tellaria.example/rrr/R-0006/v/1",
  "@type": [
    "Feature",
    "LA_Restriction"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/rrr/R-0006"
  },
  "properties": {
    "LA_RRR.rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0006"
    },
    "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
    "LA_RRR.description": "Right of way along the footpath to A-105",
    "LA_Restriction.partyRequired": true,
    "LA_RRR.party": "https://id.registry.tellaria.example/party/P-15",
    "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104",
    "LA_RRR.source": [
      "https://id.registry.tellaria.example/source/D-2004-0118"
    ],
    "VersionedObject.beginLifespanVersion": "2004-03-08T11:00:00Z",
    "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0006/v/1> a geojson:Feature,
        part1:LA_Restriction ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0006> ;
    part1:LA_RRR.description "Right of way along the footpath to A-105" ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-15> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0006" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_Restriction.partyRequired true ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:VersionedObject.beginLifespanVersion "2004-03-08T11:00:00+00:00"^^xsd:dateTime .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Tellaria LA_Restriction
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/restriction/schema.yaml
- type: object
  properties:
    id:
      type: string
      pattern: ^(https://id\.registry\.tellaria\.example/rrr/|https://id\.ashford\.tellaria\.example/restriction/)
    properties:
      type: object
      required:
      - beginLifespanVersion
    versionId:
      type: string
      pattern: ^(https://id\.registry\.tellaria\.example/rrr/|https://id\.ashford\.tellaria\.example/restriction/)
  required:
  - versionId
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.profiles.tellaria.restriction
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/restriction/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/restriction/schema.yaml)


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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/restriction/context.jsonld)

## Sources

* [LADM Part 2 implementation example: scenario (Tellaria)](https://claude.ai/artifact/YFHrcWtScrNWtWETrVvL6E)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/profiles/tellaria/restriction`

