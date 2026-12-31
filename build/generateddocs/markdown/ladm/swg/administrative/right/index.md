
# LADM LA_Right (Schema)

`ogc.ladm.swg.administrative.right` *v0.1*

A right (ISO 19152-1 LA_Right), such as ownership, with its LA_RightType.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version.
Code values are concept URIs; labels are looked up from the code list.

## Examples

### Ownership of B-102 by the Okafor couple (R-0002)
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Right",
  "id": "https://id.registry.tellaria.example/rrr/R-0002",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0002"
    },
    "type": "https://defs.ladm.example/codelist/LA_RightType/ownership",
    "share": {
      "numerator": 1,
      "denominator": 1
    },
    "shareCheck": true,
    "party": "https://id.registry.tellaria.example/party/G-01",
    "unit": "https://id.registry.tellaria.example/baunit/B-102",
    "source": [
      "https://id.registry.tellaria.example/source/D-2018-0233"
    ],
    "beginLifespanVersion": "2018-06-12T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/right/context.jsonld",
  "type": "Feature",
  "featureType": "LA_Right",
  "id": "https://id.registry.tellaria.example/rrr/R-0002",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0002"
    },
    "type": "https://defs.ladm.example/codelist/LA_RightType/ownership",
    "share": {
      "numerator": 1,
      "denominator": 1
    },
    "shareCheck": true,
    "party": "https://id.registry.tellaria.example/party/G-01",
    "unit": "https://id.registry.tellaria.example/baunit/B-102",
    "source": [
      "https://id.registry.tellaria.example/source/D-2018-0233"
    ],
    "beginLifespanVersion": "2018-06-12T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .

<https://id.registry.tellaria.example/rrr/R-0002> a <file:///github/workspace/LA_Right>,
        <https://defs.ladm.example/codelist/LA_RightType/ownership>,
        geojson:Feature .


```


### Apartment right on B-106-1 (R-0008)
A Tellaria right type, narrower than the generic value ownership.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Right",
  "id": "https://id.registry.tellaria.example/rrr/R-0008",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0008"
    },
    "type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
    "share": {
      "numerator": 1,
      "denominator": 1
    },
    "shareCheck": true,
    "party": "https://id.registry.tellaria.example/party/P-09",
    "unit": "https://id.registry.tellaria.example/baunit/B-106-1",
    "source": [
      "https://id.registry.tellaria.example/source/D-2010-0561"
    ],
    "beginLifespanVersion": "2010-09-20T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/right/context.jsonld",
  "type": "Feature",
  "featureType": "LA_Right",
  "id": "https://id.registry.tellaria.example/rrr/R-0008",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0008"
    },
    "type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
    "share": {
      "numerator": 1,
      "denominator": 1
    },
    "shareCheck": true,
    "party": "https://id.registry.tellaria.example/party/P-09",
    "unit": "https://id.registry.tellaria.example/baunit/B-106-1",
    "source": [
      "https://id.registry.tellaria.example/source/D-2010-0561"
    ],
    "beginLifespanVersion": "2010-09-20T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .

<https://id.registry.tellaria.example/rrr/R-0008> a <file:///github/workspace/LA_Right>,
        <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight>,
        geojson:Feature .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_Right
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/rrr/schema.yaml
- type: object
  properties:
    featureType:
      const: LA_Right
    properties:
      type: object
      properties:
        type:
          description: LA_RightType.
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.administrative.right
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-31'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/right/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/right/schema.yaml)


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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/right/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/administrative/right`

