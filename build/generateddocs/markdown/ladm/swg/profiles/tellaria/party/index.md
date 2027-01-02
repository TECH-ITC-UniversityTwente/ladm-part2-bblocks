
# Tellaria LA_Party (Schema)

`ogc.ladm.swg.profiles.tellaria.party` *v0.1*

Tellaria profile of LA_Party. Parties are held by the Registry. External identifiers must be pseudonymous identifiers of the Base registers; national identification numbers are not allowed. Every version records when it began and states its version URI.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Profile of `ogc.ladm.swg.party.party` for Tellaria, the fictional jurisdiction of the worked example.

- Parties are held by the Registry. External identifiers must be pseudonymous identifiers of the Base registers; national identification numbers are not allowed.
- Every version records `beginLifespanVersion` and states its version URI in `versionId`.
- Code values may come from the generic LADM code lists or from the Tellaria extensions.

## Examples

### LA_Party P-01 from the Tellaria scenario
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Party",
  "id": "https://id.registry.tellaria.example/party/P-01",
  "versionId": "https://id.registry.tellaria.example/party/P-01/v/1",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-01"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
    "name": "Anna Berg",
    "extPID": [
      {
        "namespace": "https://id.persons.tellaria.example/",
        "localId": "7f3k9q"
      }
    ],
    "beginLifespanVersion": "2015-04-02T10:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/party/context.jsonld",
  "@id": "https://id.registry.tellaria.example/party/P-01/v/1",
  "@type": [
    "Feature",
    "LA_Party"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/party/P-01"
  },
  "properties": {
    "LA_Party.pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-01"
    },
    "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
    "LA_Party.name": "Anna Berg",
    "LA_Party.extPID": [
      {
        "namespace": "https://id.persons.tellaria.example/",
        "localId": "7f3k9q"
      }
    ],
    "VersionedObject.beginLifespanVersion": "2015-04-02T10:00:00Z",
    "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/party/P-01/v/1> a geojson:Feature,
        part1:LA_Party ;
    dct:isVersionOf <https://id.registry.tellaria.example/party/P-01> ;
    part1:LA_Party.extPID [ part1:Oid.localId "7f3k9q" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Anna Berg" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-01" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2015-0101> ;
    part1:VersionedObject.beginLifespanVersion "2015-04-02T10:00:00+00:00"^^xsd:dateTime .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Tellaria LA_Party
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/schema.yaml
- type: object
  properties:
    id:
      type: string
      pattern: ^https://id\.registry\.tellaria\.example/party/
    properties:
      type: object
      required:
      - beginLifespanVersion
      properties:
        extPID:
          items:
            properties:
              namespace:
                const: https://id.persons.tellaria.example/
    versionId:
      type: string
      pattern: ^https://id\.registry\.tellaria\.example/party/
  required:
  - versionId
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.profiles.tellaria.party
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/party/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/party/schema.yaml)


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
    "LA_Party": "part1:LA_Party",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "LA_Party.pID": "part1:LA_Party.pID",
    "LA_Party.type": {
      "@id": "part1:LA_Party.type",
      "@type": "@id"
    },
    "LA_Party.name": "part1:LA_Party.name",
    "LA_Party.extPID": "part1:LA_Party.extPID",
    "LA_Party.role": {
      "@id": "part1:LA_Party.role",
      "@type": "@id"
    },
    "LA_Party.humanSex": {
      "@id": "part1:LA_Party.humanSex",
      "@type": "@id"
    },
    "LA_Party.civilStatus": {
      "@id": "part1:LA_Party.civilStatus",
      "@type": "@id"
    },
    "LA_Party.photo": {
      "@id": "part1:LA_Party.photo",
      "@type": "@id"
    },
    "LA_Party.fingerPrint": {
      "@id": "part1:LA_Party.fingerPrint",
      "@type": "@id"
    },
    "LA_Party.signature": {
      "@id": "part1:LA_Party.signature",
      "@type": "@id"
    },
    "LA_Party.unit": {
      "@id": "part1:LA_Party.unit",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/party/context.jsonld)

## Sources

* [LADM Part 2 implementation example: scenario (Tellaria)](https://claude.ai/artifact/YFHrcWtScrNWtWETrVvL6E)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/profiles/tellaria/party`

