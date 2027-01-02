
# Tellaria LA_SpatialSource (Schema)

`ogc.ladm.swg.profiles.tellaria.spatial-source` *v0.1*

Tellaria profile of LA_SpatialSource. Spatial sources are held by the Cadastre.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Profile of `ogc.ladm.swg.survey.spatial-source` for Tellaria, the fictional jurisdiction of the worked example.

- Spatial sources are held by the Cadastre.
- Code values may come from the generic LADM code lists or from the Tellaria extensions.

## Examples

### LA_SpatialSource S-2027-0007 from the Tellaria scenario
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_SpatialSource",
  "id": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "sID": {
      "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
      "localId": "S-2027-0007"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
    "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
    "acceptance": "2027-06-20T09:00:00Z",
    "recordation": "2027-06-20T09:00:00Z",
    "submission": "2027-06-02T09:00:00Z"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/spatial-source/context.jsonld",
  "@id": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
  "@type": [
    "Feature",
    "LA_SpatialSource"
  ],
  "properties": {
    "LA_Source.sID": {
      "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
      "localId": "S-2027-0007"
    },
    "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
    "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
    "LA_Source.acceptance": "2027-06-20T09:00:00Z",
    "LA_Source.recordation": "2027-06-20T09:00:00Z",
    "LA_Source.submission": "2027-06-02T09:00:00Z"
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.cadastre.tellaria.example/spatialsource/S-2027-0007> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2027-0007" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part1:LA_Source.submission "2027-06-02T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Tellaria LA_SpatialSource
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/survey/spatial-source/schema.yaml
- type: object
  properties:
    id:
      type: string
      pattern: ^https://id\.cadastre\.tellaria\.example/spatialsource/
    properties:
      type: object
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.profiles.tellaria.spatial-source
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/spatial-source/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/spatial-source/schema.yaml)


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
    "LA_SpatialSource": "part2:LA_SpatialSource",
    "LA_SpatialSource.type": {
      "@id": "part2:LA_SpatialSource.type",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/spatial-source/context.jsonld)

## Sources

* [LADM Part 2 implementation example: scenario (Tellaria)](https://claude.ai/artifact/YFHrcWtScrNWtWETrVvL6E)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/profiles/tellaria/spatial-source`

