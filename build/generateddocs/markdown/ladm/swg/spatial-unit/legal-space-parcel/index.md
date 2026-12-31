
# LADM LA_LegalSpaceParcel (Schema)

`ogc.ladm.swg.spatial-unit.legal-space-parcel` *v0.1*

A parcel (ISO 19152-2 LA_LegalSpaceParcel): a spatial unit with its parcel use types.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version.
Code values are concept URIs; labels are looked up from the code list.

## Examples

### Parcel A-102
Invented coordinates in ETRS89 / UTM zone 32N (EPSG:25832), a stand-in until the scenario's CRS is settled.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_LegalSpaceParcel",
  "id": "https://id.cadastre.tellaria.example/spatialunit/A-102",
  "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
  "place": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          500120,
          5800000
        ],
        [
          500140,
          5800000
        ],
        [
          500140,
          5800024
        ],
        [
          500120,
          5800024
        ],
        [
          500120,
          5800000
        ]
      ]
    ]
  },
  "geometry": null,
  "time": null,
  "properties": {
    "suID": {
      "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
      "localId": "A-102"
    },
    "label": "A-102",
    "type": [
      "https://defs.ladm.example/codelist/LA_ParcelUseType/residential"
    ],
    "area": [
      {
        "areaSize": 480,
        "type": "https://defs.ladm.example/codelist/LA_AreaType/officialArea"
      }
    ],
    "dimension": "https://defs.ladm.example/codelist/LA_DimensionType/2D",
    "extAddressID": [
      "https://id.ashford.tellaria.example/address/ML-3"
    ],
    "beginLifespanVersion": "1998-05-14T08:00:00Z",
    "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-parcel/context.jsonld",
  "type": "Feature",
  "featureType": "LA_LegalSpaceParcel",
  "id": "https://id.cadastre.tellaria.example/spatialunit/A-102",
  "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
  "place": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          500120,
          5800000
        ],
        [
          500140,
          5800000
        ],
        [
          500140,
          5800024
        ],
        [
          500120,
          5800024
        ],
        [
          500120,
          5800000
        ]
      ]
    ]
  },
  "geometry": null,
  "time": null,
  "properties": {
    "suID": {
      "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
      "localId": "A-102"
    },
    "label": "A-102",
    "type": [
      "https://defs.ladm.example/codelist/LA_ParcelUseType/residential"
    ],
    "area": [
      {
        "areaSize": 480,
        "type": "https://defs.ladm.example/codelist/LA_AreaType/officialArea"
      }
    ],
    "dimension": "https://defs.ladm.example/codelist/LA_DimensionType/2D",
    "extAddressID": [
      "https://id.ashford.tellaria.example/address/ML-3"
    ],
    "beginLifespanVersion": "1998-05-14T08:00:00Z",
    "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix ns1: <http://www.opengis.net/def/glossary/term/> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.cadastre.tellaria.example/spatialunit/A-102> a <file:///github/workspace/LA_LegalSpaceParcel>,
        <https://defs.ladm.example/codelist/LA_ParcelUseType/residential>,
        geojson:Feature ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500120 5800000 ) ( 500140 5800000 ) ( 500140 5800024 ) ( 500120 5800024 ) ( 500120 5800000 ) ) ) ] ;
    ns1:CoordinateReferenceSystemCRS "http://www.opengis.net/def/crs/EPSG/0/25832" .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_LegalSpaceParcel
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/spatial-unit/schema.yaml
- type: object
  properties:
    featureType:
      const: LA_LegalSpaceParcel
    properties:
      type: object
      properties:
        type:
          type: array
          items:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
          description: LA_ParcelUseType values.
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.spatial-unit.legal-space-parcel
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2026-12-31'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-parcel/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-parcel/schema.yaml)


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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-parcel/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/spatial-unit/legal-space-parcel`

