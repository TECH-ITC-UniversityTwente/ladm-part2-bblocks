
# LADM LA_Right (Schema)

`ogc.ladm.swg.administrative.right` *v0.1*

A right (ISO 19152-1 LA_Right), such as ownership, with its LA_RightType.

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

### Ownership of B-102 by the Okafor couple (R-0002)
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Right",
  "id": "https://id.registry.tellaria.example/rrr/R-0002",
  "versionId": "https://id.registry.tellaria.example/rrr/R-0002/v/1",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0002"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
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
  "@id": "https://id.registry.tellaria.example/rrr/R-0002/v/1",
  "@type": [
    "Feature",
    "LA_Right"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/rrr/R-0002"
  },
  "properties": {
    "LA_RRR.rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0002"
    },
    "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
    "LA_RRR.share": {
      "numerator": 1,
      "denominator": 1
    },
    "LA_RRR.shareCheck": true,
    "LA_RRR.party": "https://id.registry.tellaria.example/party/G-01",
    "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102",
    "LA_RRR.source": [
      "https://id.registry.tellaria.example/source/D-2018-0233"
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

<https://id.registry.tellaria.example/rrr/R-0002/v/1> a geojson:Feature,
        part1:LA_Right ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0002> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/G-01> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0002" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .


```


### Apartment right on B-106-1 (R-0008)
A Tellaria right type, narrower than the generic value ownership.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Right",
  "id": "https://id.registry.tellaria.example/rrr/R-0008",
  "versionId": "https://id.registry.tellaria.example/rrr/R-0008/v/1",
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
  "@id": "https://id.registry.tellaria.example/rrr/R-0008/v/1",
  "@type": [
    "Feature",
    "LA_Right"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/rrr/R-0008"
  },
  "properties": {
    "LA_RRR.rID": {
      "namespace": "https://id.registry.tellaria.example/rrr/",
      "localId": "R-0008"
    },
    "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
    "LA_RRR.share": {
      "numerator": 1,
      "denominator": 1
    },
    "LA_RRR.shareCheck": true,
    "LA_RRR.party": "https://id.registry.tellaria.example/party/P-09",
    "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-1",
    "LA_RRR.source": [
      "https://id.registry.tellaria.example/source/D-2010-0561"
    ],
    "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
    "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
  }
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0008/v/1> a geojson:Feature,
        part1:LA_Right ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0008> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-09> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0008" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0561> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-1> ;
    part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0561> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .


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
x-jsonld-extra-terms:
  LA_Right: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Right
  LA_Right.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Right.type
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
  itemIdentifier: ogc.ladm.swg.administrative.right
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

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
    "LA_RRR": "part1:LA_RRR",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "numerator": "part1:Fraction.numerator",
    "denominator": "part1:Fraction.denominator",
    "LA_RRR.rID": "part1:LA_RRR.rID",
    "LA_RRR.description": "part1:LA_RRR.description",
    "LA_RRR.share": "part1:LA_RRR.share",
    "LA_RRR.shareCheck": "part1:LA_RRR.shareCheck",
    "LA_RRR.timeSpec": "part1:LA_RRR.timeSpec",
    "LA_RRR.party": {
      "@id": "part1:LA_RRR.party",
      "@type": "@id"
    },
    "LA_RRR.unit": {
      "@id": "part1:LA_RRR.unit",
      "@type": "@id"
    },
    "LA_RRR.source": {
      "@id": "part1:LA_RRR.source",
      "@type": "@id"
    },
    "LA_Right": "part1:LA_Right",
    "LA_Right.type": {
      "@id": "part1:LA_Right.type",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/administrative/right/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/administrative/right`

