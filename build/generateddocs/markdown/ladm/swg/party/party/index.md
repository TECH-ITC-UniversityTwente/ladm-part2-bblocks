
# LADM LA_Party (Schema)

`ogc.ladm.swg.party.party` *v0.1*

A person, organisation or BAUnit that plays a role in land administration (ISO 19152-1 LA_Party), encoded as a JSON-FG feature without geometry.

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

### Natural person (P-01, Anna Berg)
A natural person in the Registry. Her identity is held by the Base registers and referred to by a pseudonymous identifier, never by a national identification number.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Party",
  "id": "https://id.registry.tellaria.example/party/P-01",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-01"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
    "name": "Anna Berg",
    "extPID": [
      {
        "namespace": "https://id.persons.tellaria.example/",
        "localId": "7f3k9q"
      }
    ],
    "beginLifespanVersion": "2015-04-02T10:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/context.jsonld",
  "type": "Feature",
  "featureType": "LA_Party",
  "id": "https://id.registry.tellaria.example/party/P-01",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-01"
    },
    "extPID": [
      {
        "namespace": "https://id.persons.tellaria.example/",
        "localId": "7f3k9q"
      }
    ],
    "beginLifespanVersion": "2015-04-02T10:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101",
    "LA_Party.name": "Anna Berg",
    "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/party/P-01> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "7f3k9q" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Anna Berg" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-01" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2015-0101> ;
    part1:VersionedObject.beginLifespanVersion "2015-04-02T10:00:00+00:00"^^xsd:dateTime .


```


### Bank with a party role (P-04, Northbank Ltd)
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Party",
  "id": "https://id.registry.tellaria.example/party/P-04",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-04"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
    "name": "Northbank Ltd",
    "role": [
      "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank"
    ],
    "beginLifespanVersion": "2018-06-12T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/context.jsonld",
  "type": "Feature",
  "featureType": "LA_Party",
  "id": "https://id.registry.tellaria.example/party/P-04",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-04"
    },
    "role": [
      "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank"
    ],
    "beginLifespanVersion": "2018-06-12T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
    "LA_Party.name": "Northbank Ltd",
    "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/party/P-04> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.name "Northbank Ltd" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-04" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.role <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank> ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .


```


### BAUnit as party (P-15, owner of B-105)
The right of way R-0006 benefits whoever owns B-105. The party has type baunit and refers to the BAUnit it stands for.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_Party",
  "id": "https://id.registry.tellaria.example/party/P-15",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-15"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit",
    "name": "Owner of B-105",
    "unit": [
      "https://id.registry.tellaria.example/baunit/B-105"
    ],
    "beginLifespanVersion": "2004-03-08T11:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/context.jsonld",
  "type": "Feature",
  "featureType": "LA_Party",
  "id": "https://id.registry.tellaria.example/party/P-15",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "P-15"
    },
    "beginLifespanVersion": "2004-03-08T11:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
    "LA_Party.name": "Owner of B-105",
    "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit",
    "LA_Party.unit": [
      "https://id.registry.tellaria.example/baunit/B-105"
    ]
  }
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/party/P-15> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.name "Owner of B-105" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-15" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit> ;
    part1:LA_Party.unit <https://id.registry.tellaria.example/baunit/B-105> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:VersionedObject.beginLifespanVersion "2004-03-08T11:00:00+00:00"^^xsd:dateTime .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_Party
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
      - LA_Party
      - LA_GroupParty
    properties:
      allOf:
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/versioned-object/schema.yaml
      - type: object
        required:
        - pID
        - type
        properties:
          pID:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Oid
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.pID
          type:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
            description: 'LA_PartyType: naturalPerson, nonNaturalPerson, baunit or
              group.'
          name:
            type: string
          extPID:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Oid
            description: Identifiers of the party in external registers. Profiles
              may require pseudonymous identifiers.
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.extPID
          role:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
            description: LA_PartyRoleType values.
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.role
            x-jsonld-type: '@id'
          humanSex:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.humanSex
            x-jsonld-type: '@id'
          civilStatus:
            $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.civilStatus
            x-jsonld-type: '@id'
          photo:
            type: array
            items:
              type: string
              format: uri
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.photo
            x-jsonld-type: '@id'
          fingerPrint:
            type: string
            format: uri
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.fingerPrint
            x-jsonld-type: '@id'
          signature:
            type: string
            format: uri
            x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.signature
            x-jsonld-type: '@id'
          unit:
            type: array
            items:
              $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
            description: 'Association baunitAsParty: the BAUnits this party stands
              for, when the party type is baunit.'
x-jsonld-extra-terms:
  LA_Party: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party
  namespace: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Oid.namespace
  localId: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Oid.localId
  LA_Party.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.type
    x-jsonld-type: '@id'
  LA_Party.name: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.name
  LA_Party.unit:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_Party.unit
    x-jsonld-type: '@id'
x-jsonld-prefixes:
  part1: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#
  part2: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#
  xsd: http://www.w3.org/2001/XMLSchema#
  prov: http://www.w3.org/ns/prov#
  rdf: http://www.w3.org/1999/02/22-rdf-syntax-ns#
  schema: https://schema.org/
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.party.party
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-01'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/schema.yaml)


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
    "pID": "part1:LA_Party.pID",
    "extPID": "part1:LA_Party.extPID",
    "role": {
      "@id": "part1:LA_Party.role",
      "@type": "@id"
    },
    "humanSex": {
      "@id": "part1:LA_Party.humanSex",
      "@type": "@id"
    },
    "civilStatus": {
      "@id": "part1:LA_Party.civilStatus",
      "@type": "@id"
    },
    "photo": {
      "@id": "part1:LA_Party.photo",
      "@type": "@id"
    },
    "fingerPrint": {
      "@id": "part1:LA_Party.fingerPrint",
      "@type": "@id"
    },
    "signature": {
      "@id": "part1:LA_Party.signature",
      "@type": "@id"
    },
    "LA_Party": "part1:LA_Party",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "LA_Party.type": {
      "@id": "part1:LA_Party.type",
      "@type": "@id"
    },
    "LA_Party.name": "part1:LA_Party.name",
    "LA_Party.unit": {
      "@id": "part1:LA_Party.unit",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/party/party`

