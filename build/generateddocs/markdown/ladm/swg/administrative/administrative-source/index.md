
# LADM LA_AdministrativeSource (Schema)

`ogc.ladm.swg.administrative.administrative-source` *v0.1*

A document with administrative content, such as a deed (ISO 19152-1 LA_AdministrativeSource), with its type and conveyancers.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version.
Code values are concept URIs; labels are looked up from the code list.

### Semantic uplift

The JSON-FG context maps the member name `type` to `@type`. Several LADM classes have an attribute
called `type`, and some names (`type`, `source`, `name`, `unit`, `quality`, and `party` and `share` of
group members) mean different things in different classes. A `jq` step in `semantic-uplift.yaml`
therefore qualifies these names by their UML owner class inside `properties` (for example `type` of an
LA_Right becomes `LA_Right.type`) before the JSON-LD context is applied. This lets one context serve
collections that mix parties, BAUnits, RRRs and sources. Area and volume values use `areaType` and
`volumeType`. Clients that turn this JSON into RDF must run the
same step; it is published with the block.

## Examples

### Deed of sale for A-102 (D-2018-0233)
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
    "submission": "2018-06-01T14:00:00Z",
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
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/administrative-source/context.jsonld",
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
    "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
    "submission": "2018-06-01T14:00:00Z",
    "acceptance": "2018-06-12T09:00:00Z",
    "recordation": "2018-06-12T09:00:00Z",
    "maintype": "documentDigital",
    "conveyancer": [
      "https://id.registry.tellaria.example/party/P-12"
    ],
    "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] ;
    part1:LA_Source.submission "2018-06-01T14:00:00+00:00"^^xsd:dateTime .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_AdministrativeSource
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/source/schema.yaml
- type: object
  properties:
    featureType:
      const: LA_AdministrativeSource
    properties:
      type: object
      required:
      - type
      - conveyancer
      properties:
        type:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
          description: LA_AdministrativeSourceType.
        text:
          type: string
          format: uri
          description: Link to the content of the document.
          x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_AdministrativeSource.text
          x-jsonld-type: '@id'
        rootOfTitle:
          type: boolean
          x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_AdministrativeSource.rootOfTitle
        conveyancer:
          type: array
          minItems: 1
          items:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
          description: Association conveyancerSource [1..*].
          x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_AdministrativeSource.conveyancer
          x-jsonld-type: '@id'
x-jsonld-extra-terms:
  LA_AdministrativeSource: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_AdministrativeSource
  LA_AdministrativeSource.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_AdministrativeSource.type
    x-jsonld-type: '@id'
x-jsonld-prefixes:
  part1: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#
  part2: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#
  xsd: http://www.w3.org/2001/XMLSchema#
  prov: http://www.w3.org/ns/prov#
  rdf: http://www.w3.org/1999/02/22-rdf-syntax-ns#
  schema: https://schema.org/
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.administrative.administrative-source
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-01'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/administrative-source/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/administrative-source/schema.yaml)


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
    "LA_Source.quality": "part1:LA_Source.quality",
    "LA_Source.source": "part1:LA_Source.source",
    "text": {
      "@id": "part1:LA_AdministrativeSource.text",
      "@type": "@id"
    },
    "rootOfTitle": "part1:LA_AdministrativeSource.rootOfTitle",
    "conveyancer": {
      "@id": "part1:LA_AdministrativeSource.conveyancer",
      "@type": "@id"
    },
    "LA_AdministrativeSource": "part1:LA_AdministrativeSource",
    "LA_AdministrativeSource.type": {
      "@id": "part1:LA_AdministrativeSource.type",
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
    "sID": "part1:LA_Source.sID",
    "availabilityStatus": {
      "@id": "part1:LA_Source.availabilityStatus",
      "@type": "@id"
    },
    "submission": {
      "@id": "part1:LA_Source.submission",
      "@type": "xsd:dateTime"
    },
    "acceptance": {
      "@id": "part1:LA_Source.acceptance",
      "@type": "xsd:dateTime"
    },
    "recordation": {
      "@id": "part1:LA_Source.recordation",
      "@type": "xsd:dateTime"
    },
    "lifeSpanStamp": {
      "@id": "part1:LA_Source.lifeSpanStamp",
      "@type": "xsd:dateTime"
    },
    "maintype": "part1:LA_Source.maintype",
    "extArchiveID": {
      "@id": "part1:LA_Source.extArchiveID",
      "@type": "@id"
    },
    "@version": 1.1
  }
}
```

You can find the full JSON-LD context here:
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/administrative-source/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/administrative/administrative-source`

