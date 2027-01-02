
# LADM LA_LegalSpaceBuildingUnit (Schema)

`ogc.ladm.swg.spatial-unit.legal-space-building-unit` *v0.1*

The legal space of a building unit, such as an apartment (ISO 19152-2 LA_LegalSpaceBuildingUnit), linked to the physical building unit held elsewhere.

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

### Apartment 9A (U-106-1)
Ground-floor apartment of Mill Court. The footprint is in place; the height range is not yet encoded.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_LegalSpaceBuildingUnit",
  "id": "https://id.cadastre.tellaria.example/spatialunit/U-106-1",
  "versionId": "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1",
  "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
  "place": {
    "type": "Polygon",
    "coordinates": [
      [
        [
          500110,
          5800002
        ],
        [
          500120,
          5800002
        ],
        [
          500120,
          5800010.5
        ],
        [
          500110,
          5800010.5
        ],
        [
          500110,
          5800002
        ]
      ]
    ]
  },
  "geometry": null,
  "time": null,
  "properties": {
    "suID": {
      "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
      "localId": "U-106-1"
    },
    "label": "9A",
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
    "area": [
      {
        "areaSize": 85,
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
      }
    ],
    "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
    "level": "https://id.cadastre.tellaria.example/level/L-106-0",
    "extAddressID": [
      "https://id.ashford.tellaria.example/address/ML-9A"
    ],
    "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9A",
    "beginLifespanVersion": "2010-09-20T09:00:00Z",
    "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-building-unit/context.jsonld",
  "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1",
  "@type": [
    "Feature",
    "LA_LegalSpaceBuildingUnit"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-1"
  },
  "properties": {
    "LA_SpatialUnit.suID": {
      "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
      "localId": "U-106-1"
    },
    "LA_SpatialUnit.label": "9A",
    "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
    "LA_SpatialUnit.area": [
      {
        "areaSize": 85,
        "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
      }
    ],
    "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
    "LA_SpatialUnit.level": "https://id.cadastre.tellaria.example/level/L-106-0",
    "LA_SpatialUnit.extAddressID": [
      "https://id.ashford.tellaria.example/address/ML-9A"
    ],
    "LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9A",
    "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
    "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
  },
  "dct:spatial": {
    "coordinates": [
      [
        [
          500110,
          5800002
        ],
        [
          500120,
          5800002
        ],
        [
          500120,
          5800010.5
        ],
        [
          500110,
          5800010.5
        ],
        [
          500110,
          5800002
        ]
      ]
    ],
    "@type": "Polygon"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1> a geojson:Feature,
        part2:LA_LegalSpaceBuildingUnit ;
    dct:isVersionOf <https://id.cadastre.tellaria.example/spatialunit/U-106-1> ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500110 5800002 ) ( 500120 5800002 ) ( 500120 5.80001e+06 ) ( 500110 5.80001e+06 ) ( 500110 5800002 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 85 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-9A> ;
    part1:LA_SpatialUnit.label "9A" ;
    part1:LA_SpatialUnit.level <https://id.cadastre.tellaria.example/level/L-106-0> ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "U-106-1" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID <https://id.ashford.tellaria.example/building/MC-9A> ;
    part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_LegalSpaceBuildingUnit
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/spatial-unit/schema.yaml
- type: object
  properties:
    featureType:
      const: LA_LegalSpaceBuildingUnit
    properties:
      type: object
      properties:
        type:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
          description: 'LA_BuildingUnitType: individual or shared.'
        extPhysicalBuildingUnitID:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
          description: The physical building unit, usually held by another steward.
x-jsonld-extra-terms:
  LA_LegalSpaceBuildingUnit: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_LegalSpaceBuildingUnit
  LA_LegalSpaceBuildingUnit.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_LegalSpaceBuildingUnit.type
    x-jsonld-type: '@id'
  LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID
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
  itemIdentifier: ogc.ladm.swg.spatial-unit.legal-space-building-unit
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-building-unit/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-building-unit/schema.yaml)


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
    "LA_SpatialUnit": "part1:LA_SpatialUnit",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "areaSize": "part1:LA_AreaValue.areaSize",
    "areaType": {
      "@id": "part1:LA_AreaValue.type",
      "@type": "@id"
    },
    "volumeSize": "part1:LA_VolumeValue.volumeSize",
    "volumeType": {
      "@id": "part1:LA_VolumeValue.type",
      "@type": "@id"
    },
    "LA_SpatialUnit.suID": "part1:LA_SpatialUnit.suID",
    "LA_SpatialUnit.label": "part1:LA_SpatialUnit.label",
    "LA_SpatialUnit.area": "part1:LA_SpatialUnit.area",
    "LA_SpatialUnit.volume": "part1:LA_SpatialUnit.volume",
    "LA_SpatialUnit.dimension": {
      "@id": "part1:LA_SpatialUnit.dimension",
      "@type": "@id"
    },
    "LA_SpatialUnit.surfaceRelation": {
      "@id": "part1:LA_SpatialUnit.surfaceRelation",
      "@type": "@id"
    },
    "LA_SpatialUnit.extAddressID": {
      "@id": "part1:LA_SpatialUnit.extAddressID",
      "@type": "@id"
    },
    "LA_SpatialUnit.level": {
      "@id": "part1:LA_SpatialUnit.level",
      "@type": "@id"
    },
    "LA_LegalSpaceBuildingUnit": "part2:LA_LegalSpaceBuildingUnit",
    "LA_LegalSpaceBuildingUnit.type": {
      "@id": "part2:LA_LegalSpaceBuildingUnit.type",
      "@type": "@id"
    },
    "LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID": {
      "@id": "part2:LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/legal-space-building-unit/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/spatial-unit/legal-space-building-unit`

