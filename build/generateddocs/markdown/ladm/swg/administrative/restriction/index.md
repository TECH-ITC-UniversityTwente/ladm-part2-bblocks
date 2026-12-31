
# LADM LA_Restriction (Schema)

`ogc.ladm.swg.administrative.restriction` *v0.1*

A restriction (ISO 19152-1 LA_Restriction), such as a servitude, with its LA_RestrictionType.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version.
Code values are concept URIs; labels are looked up from the code list.

## Examples

### Right of way across B-104 for the owner of B-105 (R-0006)
The party is P-15, a party of type baunit that stands for B-105.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Restriction",
  "id": "https://id.registry.tellaria.example/rrr/R-0006",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0006"
    },
    "type": "https://defs.ladm.example/codelist/LA_RestrictionType/servitude",
    "partyRequired": true,
    "description": "Right of way along the footpath to A-105",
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
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/restriction/context.jsonld",
  "type": "Feature",
  "featureType": "LA_Restriction",
  "id": "https://id.registry.tellaria.example/rrr/R-0006",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0006"
    },
    "type": "https://defs.ladm.example/codelist/LA_RestrictionType/servitude",
    "partyRequired": true,
    "description": "Right of way along the footpath to A-105",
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

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .

<https://id.registry.tellaria.example/rrr/R-0006> a <file:///github/workspace/LA_Restriction>,
        <https://defs.ladm.example/codelist/LA_RestrictionType/servitude>,
        geojson:Feature .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_Restriction
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/rrr/schema.yaml
- type: object
  properties:
    featureType:
      enum:
      - LA_Restriction
      - LA_Mortgage
    properties:
      type: object
      properties:
        partyRequired:
          type: boolean
        type:
          description: LA_RestrictionType.
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.administrative.restriction
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-31'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/restriction/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/restriction/schema.yaml)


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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/restriction/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/administrative/restriction`

