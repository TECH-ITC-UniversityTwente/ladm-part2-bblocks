
# LADM LA_BAUnit (Schema)

`ogc.ladm.swg.administrative.baunit` *v0.1*

Basic administrative unit (ISO 19152-1 LA_BAUnit): the unit to which rights, restrictions and responsibilities apply, linked to its spatial units.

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

### BAUnit B-102
The Registry's BAUnit refers to parcel A-102 in the Cadastre. Because the reference is legal evidence, it points to version 1 of the parcel.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_BAUnit",
  "id": "https://id.registry.tellaria.example/baunit/B-102",
  "versionId": "https://id.registry.tellaria.example/baunit/B-102/v/1",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "uID": {
      "namespace": "https://id.registry.tellaria.example/baunit/",
      "localId": "B-102"
    },
    "name": "3 Mill Lane",
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
    "su": [
      "https://id.cadastre.tellaria.example/spatialunit/A-102/v/1"
    ],
    "beginLifespanVersion": "2018-06-12T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/baunit/context.jsonld",
  "@id": "https://id.registry.tellaria.example/baunit/B-102/v/1",
  "@type": [
    "Feature",
    "LA_BAUnit"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/baunit/B-102"
  },
  "properties": {
    "LA_BAUnit.uID": {
      "namespace": "https://id.registry.tellaria.example/baunit/",
      "localId": "B-102"
    },
    "LA_BAUnit.name": "3 Mill Lane",
    "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
    "LA_BAUnit.su": [
      "https://id.cadastre.tellaria.example/spatialunit/A-102/v/1"
    ],
    "VersionedObject.beginLifespanVersion": "2018-06-12T09:00:00Z",
    "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/baunit/B-102/v/1> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_BAUnit.name "3 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-102/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-102" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_BAUnit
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
    versionId:
      type: string
      format: uri
      pattern: /v/[0-9]+$
      description: 'Implementation extension, not in ISO 19152-1: the version URI
        of this version ({id}/v/{n}). Versioned objects only. In RDF it identifies
        the version, which is linked to the object by dct:isVersionOf.'
    featureType:
      const: LA_BAUnit
    properties:
      allOf:
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/schema.yaml
      - type: object
        required:
        - uID
        - type
        properties:
          uID:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Oid
          name:
            type: string
          type:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
            description: 'LA_BAUnitType: basicAdministrativeUnit or leasedUnit.'
          su:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
            description: 'Association suBaunit: the spatial units of this BAUnit,
              usually held by another steward.'
          rrr:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
            description: Association unitRrr. Optional here because each RRR names
              its BAUnit in 'unit'; a service can publish the RRRs of a BAUnit as
              a link with this association role (part1:LA_BAUnit.rrr) as its relation
              type.
          source:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
            description: 'Association unitSource: administrative sources of this BAUnit.'
x-jsonld-extra-terms:
  LA_BAUnit: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit
  namespace: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Oid.namespace
  localId: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Oid.localId
  LA_BAUnit.uID: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.uID
  LA_BAUnit.name: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.name
  LA_BAUnit.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.type
    x-jsonld-type: '@id'
  LA_BAUnit.su:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.su
    x-jsonld-type: '@id'
  LA_BAUnit.rrr:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.rrr
    x-jsonld-type: '@id'
  LA_BAUnit.source:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_BAUnit.source
    x-jsonld-type: '@id'
x-jsonld-prefixes:
  part1: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#
  part2: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#
  xsd: http://www.w3.org/2001/XMLSchema#
  prov: http://www.w3.org/ns/prov#
  rdf: http://www.w3.org/1999/02/22-rdf-syntax-ns#
  schema: https://schema.org/
  dct: http://purl.org/dc/terms/
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.administrative.baunit
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/baunit/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/baunit/schema.yaml)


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
    "LA_BAUnit": "part1:LA_BAUnit",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "LA_BAUnit.uID": "part1:LA_BAUnit.uID",
    "LA_BAUnit.name": "part1:LA_BAUnit.name",
    "LA_BAUnit.type": {
      "@id": "part1:LA_BAUnit.type",
      "@type": "@id"
    },
    "LA_BAUnit.su": {
      "@id": "part1:LA_BAUnit.su",
      "@type": "@id"
    },
    "LA_BAUnit.rrr": {
      "@id": "part1:LA_BAUnit.rrr",
      "@type": "@id"
    },
    "LA_BAUnit.source": {
      "@id": "part1:LA_BAUnit.source",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/baunit/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/administrative/baunit`

