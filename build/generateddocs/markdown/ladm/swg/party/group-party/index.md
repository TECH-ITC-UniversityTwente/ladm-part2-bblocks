
# LADM LA_GroupParty (Schema)

`ogc.ladm.swg.party.group-party` *v0.1*

A group of parties with a shared interest, such as a couple or an association (ISO 19152-1 LA_GroupParty), with the members and their shares (LA_PartyMember).

[*Status*](http://www.opengis.net/def/status): Under development

## Description

`groupType` carries the LA_GroupPartyType value. In ISO 19152-1 this attribute is called `type` and
redefines `LA_Party.type`; this encoding keeps `type` for the LA_PartyType value (always *group*) and
uses `groupType` for the kind of group.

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

### Couple owning A-102 (G-01)
Ben and Clara Okafor, each with a share of 1/2. The group type is a Tellaria value that is narrower than the generic value family.
#### json
```json
{
  "type": "Feature",
  "featureType": "LA_GroupParty",
  "id": "https://id.registry.tellaria.example/party/G-01",
  "versionId": "https://id.registry.tellaria.example/party/G-01/v/1",
  "geometry": null,
  "place": null,
  "time": null,
  "properties": {
    "pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "G-01"
    },
    "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group",
    "name": "Okafor couple",
    "groupID": {
      "namespace": "https://id.registry.tellaria.example/group/",
      "localId": "G-01"
    },
    "groupType": "https://defs.tellaria.example/codelist/LA_GroupPartyType/maritalCommunity",
    "parties": [
      {
        "party": "https://id.registry.tellaria.example/party/P-02",
        "share": {
          "numerator": 1,
          "denominator": 2
        }
      },
      {
        "party": "https://id.registry.tellaria.example/party/P-03",
        "share": {
          "numerator": 1,
          "denominator": 2
        }
      }
    ],
    "beginLifespanVersion": "2018-06-12T09:00:00Z",
    "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
  }
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/group-party/context.jsonld",
  "@id": "https://id.registry.tellaria.example/party/G-01/v/1",
  "@type": [
    "Feature",
    "LA_GroupParty"
  ],
  "dct:isVersionOf": {
    "@id": "https://id.registry.tellaria.example/party/G-01"
  },
  "properties": {
    "LA_Party.pID": {
      "namespace": "https://id.registry.tellaria.example/party/",
      "localId": "G-01"
    },
    "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group",
    "LA_Party.name": "Okafor couple",
    "LA_GroupParty.groupID": {
      "namespace": "https://id.registry.tellaria.example/group/",
      "localId": "G-01"
    },
    "LA_GroupParty.type": "https://defs.tellaria.example/codelist/LA_GroupPartyType/maritalCommunity",
    "LA_GroupParty.parties": [
      {
        "LA_PartyMember.party": "https://id.registry.tellaria.example/party/P-02",
        "LA_PartyMember.share": {
          "numerator": 1,
          "denominator": 2
        }
      },
      {
        "LA_PartyMember.party": "https://id.registry.tellaria.example/party/P-03",
        "LA_PartyMember.share": {
          "numerator": 1,
          "denominator": 2
        }
      }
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

<https://id.registry.tellaria.example/party/G-01/v/1> a geojson:Feature,
        part1:LA_GroupParty ;
    dct:isVersionOf <https://id.registry.tellaria.example/party/G-01> ;
    part1:LA_GroupParty.groupID [ part1:Oid.localId "G-01" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/group/" ] ;
    part1:LA_GroupParty.parties [ part1:LA_PartyMember.party <https://id.registry.tellaria.example/party/P-02> ;
            part1:LA_PartyMember.share [ part1:Fraction.denominator 2 ;
                    part1:Fraction.numerator 1 ] ],
        [ part1:LA_PartyMember.party <https://id.registry.tellaria.example/party/P-03> ;
            part1:LA_PartyMember.share [ part1:Fraction.denominator 2 ;
                    part1:Fraction.numerator 1 ] ] ;
    part1:LA_GroupParty.type <https://defs.tellaria.example/codelist/LA_GroupPartyType/maritalCommunity> ;
    part1:LA_Party.name "Okafor couple" ;
    part1:LA_Party.pID [ part1:Oid.localId "G-01" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM LA_GroupParty
allOf:
- $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/party/schema.yaml
- type: object
  properties:
    featureType:
      const: LA_GroupParty
    properties:
      type: object
      required:
      - groupID
      - groupType
      - parties
      properties:
        type:
          const: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group
        groupID:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Oid
        groupType:
          $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/CodeValue
          description: LA_GroupPartyType. Named 'type' in ISO 19152-1, where it redefines
            LA_Party.type; renamed here so that both values can be given.
        parties:
          type: array
          minItems: 2
          description: 'Association class LA_PartyMember: the member parties and their
            shares.'
          items:
            type: object
            required:
            - party
            properties:
              party:
                $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Ref
              share:
                $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/Fraction
              beginLifespanVersion:
                $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/DateTime
              endLifespanVersion:
                $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/core/datatypes/schema.yaml#/$defs/DateTime
x-jsonld-extra-terms:
  LA_GroupParty: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_GroupParty
  LA_PartyMember: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_PartyMember
  numerator: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Fraction.numerator
  denominator: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#Fraction.denominator
  LA_PartyMember.party:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_PartyMember.party
    x-jsonld-type: '@id'
  LA_PartyMember.share: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_PartyMember.share
  LA_GroupParty.groupID: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_GroupParty.groupID
  LA_GroupParty.parties: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_GroupParty.parties
  LA_GroupParty.type:
    x-jsonld-id: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#LA_GroupParty.type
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
  itemIdentifier: ogc.ladm.swg.party.group-party
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/group-party/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/group-party/schema.yaml)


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
    "LA_Party": "part1:LA_Party",
    "namespace": "part1:Oid.namespace",
    "localId": "part1:Oid.localId",
    "LA_Party.pID": "part1:LA_Party.pID",
    "LA_Party.type": {
      "@id": "part1:LA_Party.type",
      "@type": "@id"
    },
    "LA_Party.name": "part1:LA_Party.name",
    "LA_Party.extPID": "part1:LA_Party.extPID",
    "LA_Party.role": {
      "@id": "part1:LA_Party.role",
      "@type": "@id"
    },
    "LA_Party.humanSex": {
      "@id": "part1:LA_Party.humanSex",
      "@type": "@id"
    },
    "LA_Party.civilStatus": {
      "@id": "part1:LA_Party.civilStatus",
      "@type": "@id"
    },
    "LA_Party.photo": {
      "@id": "part1:LA_Party.photo",
      "@type": "@id"
    },
    "LA_Party.fingerPrint": {
      "@id": "part1:LA_Party.fingerPrint",
      "@type": "@id"
    },
    "LA_Party.signature": {
      "@id": "part1:LA_Party.signature",
      "@type": "@id"
    },
    "LA_Party.unit": {
      "@id": "part1:LA_Party.unit",
      "@type": "@id"
    },
    "LA_GroupParty": "part1:LA_GroupParty",
    "LA_PartyMember": "part1:LA_PartyMember",
    "numerator": "part1:Fraction.numerator",
    "denominator": "part1:Fraction.denominator",
    "LA_PartyMember.party": {
      "@id": "part1:LA_PartyMember.party",
      "@type": "@id"
    },
    "LA_PartyMember.share": "part1:LA_PartyMember.share",
    "LA_GroupParty.groupID": "part1:LA_GroupParty.groupID",
    "LA_GroupParty.parties": "part1:LA_GroupParty.parties",
    "LA_GroupParty.type": {
      "@id": "part1:LA_GroupParty.type",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/party/group-party/context.jsonld)

## Sources

* [ISO 19152-1:2024, LADM Part 1: Generic conceptual model](https://www.iso.org/standard/81263.html)
* [ISO 19152-2:2025, LADM Part 2: Land registration](https://www.iso.org/standard/81264.html)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/party/group-party`

