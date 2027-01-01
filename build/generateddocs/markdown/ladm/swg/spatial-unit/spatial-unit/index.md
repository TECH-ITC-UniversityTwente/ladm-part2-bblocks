
# LADM LA_SpatialUnit (Schema)

`ogc.ladm.swg.spatial-unit.spatial-unit` *v0.1*

A spatial unit (ISO 19152-1 LA_SpatialUnit) as a JSON-FG feature: the geometry goes in 'place' (any CRS) and optionally in 'geometry' (WGS 84).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

The UML attribute `geometry` of LA_SpatialUnit is encoded with JSON-FG: `place` carries the geometry in the
CRS named by `coordRefSys`, and `geometry` may carry a WGS 84 copy for GeoJSON clients.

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

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_SpatialUnit
allOf:
- $ref: https://opengeospatial.github.io/bblocks/annotated-schemas/geo/json-fg/feature/schema.yaml
- type: object
  required:
  - id
  - featureType
  - properties
  properties:
    id:
      type: string
      format: uri
      description: URI of this object, minted by its steward.
    featureType:
      enum:
      - LA_SpatialUnit
      - LA_LegalSpaceParcel
      - LA_LegalSpaceBuildingUnit
      - LA_LegalSpaceUtilityNetworkElement
      - LA_LegalSpaceCivilEngineeringElement
    properties:
      allOf:
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/schema.yaml
      - type: object
        required:
        - suID
        properties:
          suID:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Oid
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.suID
          label:
            type: string
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.label
          area:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/AreaValue
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.area
          volume:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/VolumeValue
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.volume
          dimension:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
            description: LA_DimensionType.
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.dimension
            x-jsonld-type: '@id'
          surfaceRelation:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
            description: LA_SurfaceRelationType.
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.surfaceRelation
            x-jsonld-type: '@id'
          extAddressID:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
            description: Addresses, usually held by another steward.
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.extAddressID
            x-jsonld-type: '@id'
          level:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
            description: Association suLevel [0..1].
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit.level
            x-jsonld-type: '@id'
x-jsonld-extra-terms:
  LA_SpatialUnit: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_SpatialUnit
  namespace: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Oid.namespace
  localId: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Oid.localId
  areaSize: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_AreaValue.areaSize
  areaType:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_AreaValue.type
    x-jsonld-type: '@id'
  volumeSize: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_VolumeValue.volumeSize
  volumeType:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_VolumeValue.type
    x-jsonld-type: '@id'
x-jsonld-prefixes:
  part1: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#
  part2: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#
  xsd: http://www.w3.org/2001/XMLSchema#
  prov: http://www.w3.org/ns/prov#
  rdf: http://www.w3.org/1999/02/22-rdf-syntax-ns#
  schema: https://schema.org/
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.spatial-unit.spatial-unit
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-01'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/spatial-unit/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/spatial-unit/schema.yaml)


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
    "VersionedObject.quality": "part1:VersionedObject.quality",
    "VersionedObject": "part1:VersionedObject",
    "beginLifespanVersion": {
      "@id": "part1:VersionedObject.beginLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "endLifespanVersion": {
      "@id": "part1:VersionedObject.endLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "beginRealWorldLifespanVersion": {
      "@id": "part1:VersionedObject.beginRealWorldLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "endRealWorldLifespanVersion": {
      "@id": "part1:VersionedObject.endRealWorldLifespanVersion",
      "@type": "xsd:dateTime"
    },
    "responsibleParty": "part1:VersionedObject.source",
    "beginEvent": {
      "@id": "part1:VersionedObject.beginEvent",
      "@type": "@id"
    },
    "endEvent": {
      "@id": "part1:VersionedObject.endEvent",
      "@type": "@id"
    },
    "derivedFrom": {
      "@id": "prov:wasDerivedFrom",
      "@type": "@id"
    },
    "suID": "part1:LA_SpatialUnit.suID",
    "label": "part1:LA_SpatialUnit.label",
    "area": "part1:LA_SpatialUnit.area",
    "volume": "part1:LA_SpatialUnit.volume",
    "dimension": {
      "@id": "part1:LA_SpatialUnit.dimension",
      "@type": "@id"
    },
    "surfaceRelation": {
      "@id": "part1:LA_SpatialUnit.surfaceRelation",
      "@type": "@id"
    },
    "extAddressID": {
      "@id": "part1:LA_SpatialUnit.extAddressID",
      "@type": "@id"
    },
    "level": {
      "@id": "part1:LA_SpatialUnit.level",
      "@type": "@id"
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/spatial-unit/spatial-unit/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/spatial-unit/spatial-unit`

