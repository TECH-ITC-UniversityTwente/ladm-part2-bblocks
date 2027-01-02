
# LADM LA_SpatialSource (Schema)

`ogc.ladm.swg.survey.spatial-source` *v0.1*

A source with spatial content, such as a survey (ISO 19152-2 LA_SpatialSource), with its LA_SpatialSourceType.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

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

### Survey of the subdivision of A-104 (S-2027-0007)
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
    "submission": "2027-06-02T09:00:00Z",
    "acceptance": "2027-06-20T09:00:00Z",
    "recordation": "2027-06-20T09:00:00Z"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/survey/spatial-source/context.jsonld",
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
    "LA_Source.submission": "2027-06-02T09:00:00Z",
    "LA_Source.acceptance": "2027-06-20T09:00:00Z",
    "LA_Source.recordation": "2027-06-20T09:00:00Z"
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
title: LADM LA_SpatialSource
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/source/schema.yaml
- type: object
  properties:
    featureType:
      const: LA_SpatialSource
    properties:
      type: object
      required:
      - type
      properties:
        type:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
          description: LA_SpatialSourceType.
x-jsonld-extra-terms:
  LA_SpatialSource: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_SpatialSource
  LA_SpatialSource.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_SpatialSource.type
    x-jsonld-type: '@id'
x-jsonld-prefixes:
  part2: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#
  part1: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#
  xsd: http://www.w3.org/2001/XMLSchema#
  prov: http://www.w3.org/ns/prov#
  rdf: http://www.w3.org/1999/02/22-rdf-syntax-ns#
  schema: https://schema.org/
  dct: http://purl.org/dc/terms/
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.survey.spatial-source
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/survey/spatial-source/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/survey/spatial-source/schema.yaml)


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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/survey/spatial-source/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/survey/spatial-source`

