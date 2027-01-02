
# Tellaria LA_AdministrativeSource (Schema)

`ogc.ladm.swg.profiles.tellaria.administrative-source` *v0.1*

Tellaria profile of LA_AdministrativeSource. Deeds are held by the Registry; permits and decisions by the Municipality.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Profile of `ogc.ladm.swg.administrative.administrative-source` for Tellaria, the fictional jurisdiction of the worked example.

- Deeds are held by the Registry; permits and decisions by the Municipality.
- Code values may come from the generic LADM code lists or from the Tellaria extensions.

## Examples

### LA_AdministrativeSource D-2018-0233 from the Tellaria scenario
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_AdministrativeSource",
  "id": "https://id.registry.tellaria.example/source/D-2018-0233",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "sID": {
      "namespace": "https://id.registry.tellaria.example/source/",
      "localId": "D-2018-0233"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
    "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
    "acceptance": "2018-06-12T09:00:00Z",
    "recordation": "2018-06-12T09:00:00Z",
    "maintype": "documentDigital",
    "conveyancer": [
      "https://id.registry.tellaria.example/party/P-12"
    ]
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/administrative-source/context.jsonld",
  "@id": "https://id.registry.tellaria.example/source/D-2018-0233",
  "@type": [
    "Feature",
    "LA_AdministrativeSource"
  ],
  "properties": {
    "LA_Source.sID": {
      "namespace": "https://id.registry.tellaria.example/source/",
      "localId": "D-2018-0233"
    },
    "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
    "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
    "LA_Source.acceptance": "2018-06-12T09:00:00Z",
    "LA_Source.recordation": "2018-06-12T09:00:00Z",
    "LA_Source.maintype": "documentDigital",
    "LA_AdministrativeSource.conveyancer": [
      "https://id.registry.tellaria.example/party/P-12"
    ]
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/source/D-2018-0233> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2018-06-12T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2018-06-12T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2018-0233" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Tellaria LA_AdministrativeSource
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/administrative-source/schema.yaml
- type: object
  properties:
    id:
      type: string
      pattern: ^(https://id\.registry\.tellaria\.example/source/|https://id\.ashford\.tellaria\.example/(permit|decision)/)
    properties:
      type: object
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.profiles.tellaria.administrative-source
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/administrative-source/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/administrative-source/schema.yaml)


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
    "LA_Source": "part1:LA_Source",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "LA_Source.sID": "part1:LA_Source.sID",
    "LA_Source.availabilityStatus": {
      "@id": "part1:LA_Source.availabilityStatus",
      "@type": "@id"
    },
    "LA_Source.submission": {
      "@id": "part1:LA_Source.submission",
      "@type": "xsd:dateTime"
    },
    "LA_Source.acceptance": {
      "@id": "part1:LA_Source.acceptance",
      "@type": "xsd:dateTime"
    },
    "LA_Source.recordation": {
      "@id": "part1:LA_Source.recordation",
      "@type": "xsd:dateTime"
    },
    "LA_Source.lifeSpanStamp": {
      "@id": "part1:LA_Source.lifeSpanStamp",
      "@type": "xsd:dateTime"
    },
    "LA_Source.maintype": "part1:LA_Source.maintype",
    "LA_Source.extArchiveID": {
      "@id": "part1:LA_Source.extArchiveID",
      "@type": "@id"
    },
    "LA_Source.quality": "part1:LA_Source.quality",
    "LA_Source.source": "part1:LA_Source.source",
    "LA_AdministrativeSource": "part1:LA_AdministrativeSource",
    "LA_AdministrativeSource.type": {
      "@id": "part1:LA_AdministrativeSource.type",
      "@type": "@id"
    },
    "LA_AdministrativeSource.text": {
      "@id": "part1:LA_AdministrativeSource.text",
      "@type": "@id"
    },
    "LA_AdministrativeSource.rootOfTitle": "part1:LA_AdministrativeSource.rootOfTitle",
    "LA_AdministrativeSource.conveyancer": {
      "@id": "part1:LA_AdministrativeSource.conveyancer",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/administrative-source/context.jsonld)

## Sources

* [LADM Part 2 implementation example: scenario (Tellaria)](https://claude.ai/artifact/YFHrcWtScrNWtWETrVvL6E)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/profiles/tellaria/administrative-source`

