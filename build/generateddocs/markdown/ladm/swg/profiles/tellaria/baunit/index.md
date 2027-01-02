
# Tellaria LA_BAUnit (Schema)

`ogc.ladm.swg.profiles.tellaria.baunit` *v0.1*

Tellaria profile of LA_BAUnit. BAUnits are held by the Registry, or by the Municipality for public-law zones. A BAUnit refers to a specific version of each of its spatial units, because the reference is legal evidence; when one of them gets a new version, the Registry records a new version of the BAUnit. Every version records when it began and states its version URI.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Profile of `ogc.ladm.swg.administrative.baunit` for Tellaria, the fictional jurisdiction of the worked example.

- BAUnits are held by the Registry, or by the Municipality for public-law zones. A BAUnit refers to a specific version of each of its spatial units, because the reference is legal evidence; when one of them gets a new version, the Registry records a new version of the BAUnit.
- Every version records `beginLifespanVersion` and states its version URI in `versionId`.
- Code values may come from the generic LADM code lists or from the Tellaria extensions.

## Examples

### LA_BAUnit B-102 from the Tellaria scenario
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_BAUnit",
  "id": "https://id.registry.tellaria.example/baunit/B-102",
  "versionId": "https://id.registry.tellaria.example/baunit/B-102/v/1",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "uID": {
      "namespace": "https://id.registry.tellaria.example/baunit/",
      "localId": "B-102"
    },
    "name": "3 Mill Lane",
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
    "su": [
      "https://id.cadastre.tellaria.example/spatialunit/A-102/v/1"
    ],
    "beginLifespanVersion": "1998-05-14T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/baunit/context.jsonld",
  "@id": "https://id.registry.tellaria.example/baunit/B-102/v/1",
  "@type": [
    "Feature",
    "LA_BAUnit"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/baunit/B-102"
  },
  "properties": {
    "LA_BAUnit.uID": {
      "namespace": "https://id.registry.tellaria.example/baunit/",
      "localId": "B-102"
    },
    "LA_BAUnit.name": "3 Mill Lane",
    "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
    "LA_BAUnit.su": [
      "https://id.cadastre.tellaria.example/spatialunit/A-102/v/1"
    ],
    "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
    "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/baunit/B-102/v/1> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_BAUnit.name "3 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-102/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-102" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Tellaria LA_BAUnit
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/baunit/schema.yaml
- type: object
  properties:
    id:
      type: string
      pattern: ^(https://id\.registry\.tellaria\.example/baunit/|https://id\.ashford\.tellaria\.example/baunit/)
    properties:
      type: object
      required:
      - beginLifespanVersion
      properties:
        su:
          minItems: 1
          items:
            pattern: /v/[0-9]+$
    versionId:
      type: string
      pattern: ^(https://id\.registry\.tellaria\.example/baunit/|https://id\.ashford\.tellaria\.example/baunit/)
  required:
  - versionId
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.profiles.tellaria.baunit
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/baunit/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/baunit/schema.yaml)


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
    "LA_BAUnit": "part1:LA_BAUnit",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "LA_BAUnit.uID": "part1:LA_BAUnit.uID",
    "LA_BAUnit.name": "part1:LA_BAUnit.name",
    "LA_BAUnit.type": {
      "@id": "part1:LA_BAUnit.type",
      "@type": "@id"
    },
    "LA_BAUnit.su": {
      "@id": "part1:LA_BAUnit.su",
      "@type": "@id"
    },
    "LA_BAUnit.rrr": {
      "@id": "part1:LA_BAUnit.rrr",
      "@type": "@id"
    },
    "LA_BAUnit.source": {
      "@id": "part1:LA_BAUnit.source",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/baunit/context.jsonld)

## Sources

* [LADM Part 2 implementation example: scenario (Tellaria)](https://claude.ai/artifact/YFHrcWtScrNWtWETrVvL6E)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/profiles/tellaria/baunit`

