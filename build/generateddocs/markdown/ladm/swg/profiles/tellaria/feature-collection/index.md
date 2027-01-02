
# Tellaria feature collection (Schema)

`ogc.ladm.swg.profiles.tellaria.feature-collection` *v0.1*

A collection of Tellaria objects, such as the change set an agency sends after an event. Includes the rule that current ownership shares of a BAUnit add up to 1.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

Any collection of Tellaria objects. The examples are the change sets of each agency for each event in 2027.
Every feature must conform to the Tellaria profile of its class. A whole dataset, with rules that only a
complete dataset can satisfy, is the Tellaria dataset block.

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

### E1 Transfer of A-101: change set of the Registry
The versions that event E1 started or ended in the Registry.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2027-0101",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2027-0101"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-03-15T10:00:00Z",
        "recordation": "2027-03-15T10:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-14",
      "versionId": "https://id.registry.tellaria.example/party/P-14/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-14"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Malik Rahman",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "r7j2ku"
          }
        ],
        "beginLifespanVersion": "2027-03-15T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0001",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0001/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0001"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-01",
        "unit": "https://id.registry.tellaria.example/baunit/B-101",
        "source": [
          "https://id.registry.tellaria.example/source/D-2015-0101"
        ],
        "beginLifespanVersion": "2015-04-02T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101",
        "endLifespanVersion": "2027-03-15T10:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0101"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0012",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0012/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0012"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-14",
        "unit": "https://id.registry.tellaria.example/baunit/B-101",
        "source": [
          "https://id.registry.tellaria.example/source/D-2027-0101"
        ],
        "beginLifespanVersion": "2027-03-15T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.registry.tellaria.example/source/D-2027-0101",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2027-0101"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-03-15T10:00:00Z",
        "LA_Source.recordation": "2027-03-15T10:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-14/v/1",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/party/P-14"
      },
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-14"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Malik Rahman",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "r7j2ku"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2027-03-15T10:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0001/v/1",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0001"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0001"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-01",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2015-0101"
        ],
        "VersionedObject.beginLifespanVersion": "2015-04-02T10:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101",
        "VersionedObject.endLifespanVersion": "2027-03-15T10:00:00Z",
        "VersionedObject.endEvent": "https://id.registry.tellaria.example/source/D-2027-0101"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0012/v/1",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0012"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0012"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-14",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0101"
        ],
        "VersionedObject.beginLifespanVersion": "2027-03-15T10:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/party/P-14/v/1> a geojson:Feature,
        part1:LA_Party ;
    dct:isVersionOf <https://id.registry.tellaria.example/party/P-14> ;
    part1:LA_Party.extPID [ part1:Oid.localId "r7j2ku" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Malik Rahman" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-14" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0101> ;
    part1:VersionedObject.beginLifespanVersion "2027-03-15T10:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0001/v/1> a geojson:Feature,
        part1:LA_Right ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0001> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-01> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0001" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2015-0101> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2015-0101> ;
    part1:VersionedObject.beginLifespanVersion "2015-04-02T10:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.registry.tellaria.example/source/D-2027-0101> ;
    part1:VersionedObject.endLifespanVersion "2027-03-15T10:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0012/v/1> a geojson:Feature,
        part1:LA_Right ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0012> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-14> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0012" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0101> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0101> ;
    part1:VersionedObject.beginLifespanVersion "2027-03-15T10:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/source/D-2027-0101> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2027-03-15T10:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2027-03-15T10:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2027-0101" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.registry.tellaria.example/party/P-14/v/1>,
        <https://id.registry.tellaria.example/rrr/R-0001/v/1>,
        <https://id.registry.tellaria.example/rrr/R-0012/v/1>,
        <https://id.registry.tellaria.example/source/D-2027-0101> .


```


### E2 Mortgage on A-101: change set of the Registry
The versions that event E2 started or ended in the Registry.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/M-2027-0102",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2027-0102"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-03-15T10:30:00Z",
        "recordation": "2027-03-15T10:30:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Mortgage",
      "id": "https://id.registry.tellaria.example/rrr/R-0013",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0013/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0013"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "amount": {
          "value": 310000,
          "currency": "EUR"
        },
        "interestRate": 3.4,
        "ranking": 1,
        "mortgageType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#linear",
        "right": [
          "https://id.registry.tellaria.example/rrr/R-0012"
        ],
        "party": "https://id.registry.tellaria.example/party/P-04",
        "unit": "https://id.registry.tellaria.example/baunit/B-101",
        "source": [
          "https://id.registry.tellaria.example/source/M-2027-0102"
        ],
        "beginLifespanVersion": "2027-03-15T10:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2027-0102"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.registry.tellaria.example/source/M-2027-0102",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2027-0102"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-03-15T10:30:00Z",
        "LA_Source.recordation": "2027-03-15T10:30:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0013/v/1",
      "@type": [
        "Feature",
        "LA_Mortgage"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0013"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0013"
        },
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "LA_Mortgage.amount": {
          "value": 310000,
          "currency": "EUR"
        },
        "LA_Mortgage.interestRate": 3.4,
        "LA_Mortgage.ranking": 1,
        "LA_Mortgage.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#linear",
        "LA_Mortgage.right": [
          "https://id.registry.tellaria.example/rrr/R-0012"
        ],
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-04",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/M-2027-0102"
        ],
        "VersionedObject.beginLifespanVersion": "2027-03-15T10:30:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/M-2027-0102"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0013/v/1> a geojson:Feature,
        part2:LA_Mortgage ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0013> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-04> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0013" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2027-0102> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2027-0102> ;
    part1:VersionedObject.beginLifespanVersion "2027-03-15T10:30:00+00:00"^^xsd:dateTime ;
    part2:LA_Mortgage.amount [ rdf:value 310000 ;
            schema:currency "EUR" ] ;
    part2:LA_Mortgage.interestRate 3.4e+00 ;
    part2:LA_Mortgage.ranking 1 ;
    part2:LA_Mortgage.right <https://id.registry.tellaria.example/rrr/R-0012> ;
    part2:LA_Mortgage.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#linear> .

<https://id.registry.tellaria.example/source/M-2027-0102> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ;
    part1:LA_Source.acceptance "2027-03-15T10:30:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2027-03-15T10:30:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "M-2027-0102" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.registry.tellaria.example/rrr/R-0013/v/1>,
        <https://id.registry.tellaria.example/source/M-2027-0102> .


```


### E3 Subdivision of A-104: change set of the Municipality
The versions that event E3 started or ended in the Municipality.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.ashford.tellaria.example/permit/SUB-2027-03",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.ashford.tellaria.example/permit/",
          "localId": "SUB-2027-03"
        },
        "type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/subdivisionPermit",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-05-10T09:00:00Z",
        "recordation": "2027-05-10T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ]
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.ashford.tellaria.example/permit/SUB-2027-03",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.ashford.tellaria.example/permit/",
          "localId": "SUB-2027-03"
        },
        "LA_AdministrativeSource.type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/subdivisionPermit",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-05-10T09:00:00Z",
        "LA_Source.recordation": "2027-05-10T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ]
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.ashford.tellaria.example/permit/SUB-2027-03> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-05> ;
    part1:LA_AdministrativeSource.type <https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/subdivisionPermit> ;
    part1:LA_Source.acceptance "2027-05-10T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2027-05-10T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "SUB-2027-03" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/permit/" ] .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.ashford.tellaria.example/permit/SUB-2027-03> .


```


### E3 Subdivision of A-104: change set of the Cadastre
The versions that event E3 started or ended in the Cadastre.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2027-0007"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-06-20T09:00:00Z",
        "recordation": "2027-06-20T09:00:00Z",
        "submission": "2027-06-02T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-104",
      "versionId": "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500078,
              5800000
            ],
            [
              500108,
              5800000
            ],
            [
              500108,
              5800030
            ],
            [
              500078,
              5800030
            ],
            [
              500078,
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
          "localId": "A-104"
        },
        "label": "A-104",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ],
        "area": [
          {
            "areaSize": 900,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "endLifespanVersion": "2027-06-20T09:00:00Z",
        "endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-107",
      "versionId": "https://id.cadastre.tellaria.example/spatialunit/A-107/v/1",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500078,
              5800000
            ],
            [
              500098,
              5800000
            ],
            [
              500098,
              5800030
            ],
            [
              500078,
              5800030
            ],
            [
              500078,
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
          "localId": "A-107"
        },
        "label": "A-107",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ],
        "area": [
          {
            "areaSize": 600,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-06-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-108",
      "versionId": "https://id.cadastre.tellaria.example/spatialunit/A-108/v/1",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500098,
              5800000
            ],
            [
              500108,
              5800000
            ],
            [
              500108,
              5800030
            ],
            [
              500098,
              5800030
            ],
            [
              500098,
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
          "localId": "A-108"
        },
        "label": "A-108",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ],
        "area": [
          {
            "areaSize": 300,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-06-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ]
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2027-0007"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-06-20T09:00:00Z",
        "LA_Source.recordation": "2027-06-20T09:00:00Z",
        "LA_Source.submission": "2027-06-02T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.cadastre.tellaria.example/spatialunit/A-104"
      },
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-104"
        },
        "LA_SpatialUnit.label": "A-104",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 900,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "VersionedObject.endLifespanVersion": "2027-06-20T09:00:00Z",
        "VersionedObject.endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500078,
              5800000
            ],
            [
              500108,
              5800000
            ],
            [
              500108,
              5800030
            ],
            [
              500078,
              5800030
            ],
            [
              500078,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-107/v/1",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.cadastre.tellaria.example/spatialunit/A-107"
      },
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-107"
        },
        "LA_SpatialUnit.label": "A-107",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 600,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "2027-06-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "VersionedObject.derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ]
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500078,
              5800000
            ],
            [
              500098,
              5800000
            ],
            [
              500098,
              5800030
            ],
            [
              500078,
              5800030
            ],
            [
              500078,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-108/v/1",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.cadastre.tellaria.example/spatialunit/A-108"
      },
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-108"
        },
        "LA_SpatialUnit.label": "A-108",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 300,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "2027-06-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "VersionedObject.derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ]
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500098,
              5800000
            ],
            [
              500108,
              5800000
            ],
            [
              500108,
              5800030
            ],
            [
              500098,
              5800030
            ],
            [
              500098,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.cadastre.tellaria.example/spatialunit/A-107/v/1> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:isVersionOf <https://id.cadastre.tellaria.example/spatialunit/A-107> ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500078 5800000 ) ( 500098 5800000 ) ( 500098 5800030 ) ( 500078 5800030 ) ( 500078 5800000 ) ) ) ] ;
    prov:wasDerivedFrom <https://id.cadastre.tellaria.example/spatialunit/A-104/v/1> ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 600 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "A-107" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-107" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2027-0007> ;
    part1:VersionedObject.beginLifespanVersion "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> .

<https://id.cadastre.tellaria.example/spatialunit/A-108/v/1> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:isVersionOf <https://id.cadastre.tellaria.example/spatialunit/A-108> ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500098 5800000 ) ( 500108 5800000 ) ( 500108 5800030 ) ( 500098 5800030 ) ( 500098 5800000 ) ) ) ] ;
    prov:wasDerivedFrom <https://id.cadastre.tellaria.example/spatialunit/A-104/v/1> ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 300 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "A-108" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-108" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2027-0007> ;
    part1:VersionedObject.beginLifespanVersion "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> .

<https://id.cadastre.tellaria.example/spatialunit/A-104/v/1> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:isVersionOf <https://id.cadastre.tellaria.example/spatialunit/A-104> ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500078 5800000 ) ( 500108 5800000 ) ( 500108 5800030 ) ( 500078 5800030 ) ( 500078 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 900 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "A-104" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-104" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.cadastre.tellaria.example/spatialsource/S-2027-0007> ;
    part1:VersionedObject.endLifespanVersion "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> .

<https://id.cadastre.tellaria.example/spatialsource/S-2027-0007> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2027-0007" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part1:LA_Source.submission "2027-06-02T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.cadastre.tellaria.example/spatialsource/S-2027-0007>,
        <https://id.cadastre.tellaria.example/spatialunit/A-104/v/1>,
        <https://id.cadastre.tellaria.example/spatialunit/A-107/v/1>,
        <https://id.cadastre.tellaria.example/spatialunit/A-108/v/1> .


```


### E3 Subdivision of A-104: change set of the Registry
The versions that event E3 started or ended in the Registry.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2027-0240",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2027-0240"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-07-01T09:00:00Z",
        "recordation": "2027-07-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-104",
      "versionId": "https://id.registry.tellaria.example/baunit/B-104/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-104"
        },
        "name": "Mill Lane, lot A-104",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0005",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0005/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0005"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "unit": "https://id.registry.tellaria.example/baunit/B-104",
        "source": [
          "https://id.registry.tellaria.example/source/D-2021-0310"
        ],
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Restriction",
      "id": "https://id.registry.tellaria.example/rrr/R-0006",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0006/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0006"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "unit": "https://id.registry.tellaria.example/baunit/B-104",
        "source": [
          "https://id.registry.tellaria.example/source/D-2004-0118"
        ],
        "beginLifespanVersion": "2004-03-08T11:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-107",
      "versionId": "https://id.registry.tellaria.example/baunit/B-107/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-107"
        },
        "name": "Mill Lane, lot A-107",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-107/v/1"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-108",
      "versionId": "https://id.registry.tellaria.example/baunit/B-108/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-108"
        },
        "name": "Mill Lane, lot A-108",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-108/v/1"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0014",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0014/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0014"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "unit": "https://id.registry.tellaria.example/baunit/B-107",
        "source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0015",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0015/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0015"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "unit": "https://id.registry.tellaria.example/baunit/B-108",
        "source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Restriction",
      "id": "https://id.registry.tellaria.example/rrr/R-0016",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0016/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0016"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "unit": "https://id.registry.tellaria.example/baunit/B-108",
        "source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0006"
        ]
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.registry.tellaria.example/source/D-2027-0240",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2027-0240"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-07-01T09:00:00Z",
        "LA_Source.recordation": "2027-07-01T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-104/v/1",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/baunit/B-104"
      },
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-104"
        },
        "LA_BAUnit.name": "Mill Lane, lot A-104",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "VersionedObject.endLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.endEvent": "https://id.registry.tellaria.example/source/D-2027-0240"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0005/v/1",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0005"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0005"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-06",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2021-0310"
        ],
        "VersionedObject.beginLifespanVersion": "2021-10-11T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310",
        "VersionedObject.endLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.endEvent": "https://id.registry.tellaria.example/source/D-2027-0240"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0006/v/1",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0006"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0006"
        },
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "LA_RRR.description": "Right of way along the footpath to A-105",
        "LA_Restriction.partyRequired": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-15",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2004-0118"
        ],
        "VersionedObject.beginLifespanVersion": "2004-03-08T11:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
        "VersionedObject.endLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.endEvent": "https://id.registry.tellaria.example/source/D-2027-0240"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-107/v/1",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/baunit/B-107"
      },
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-107"
        },
        "LA_BAUnit.name": "Mill Lane, lot A-107",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-107/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "VersionedObject.derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-108/v/1",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/baunit/B-108"
      },
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-108"
        },
        "LA_BAUnit.name": "Mill Lane, lot A-108",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-108/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "VersionedObject.derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0014/v/1",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0014"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0014"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-06",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-107",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "VersionedObject.beginLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "VersionedObject.derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0015/v/1",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0015"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0015"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-06",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-108",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "VersionedObject.beginLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "VersionedObject.derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0016/v/1",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0016"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0016"
        },
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "LA_RRR.description": "Right of way along the footpath to A-105",
        "LA_Restriction.partyRequired": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-15",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-108",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "VersionedObject.beginLifespanVersion": "2027-07-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "VersionedObject.derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0006"
        ]
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/baunit/B-104/v/1> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_BAUnit.name "Mill Lane, lot A-104" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-104/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-104" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.endLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-107/v/1> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.registry.tellaria.example/baunit/B-107> ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_BAUnit.name "Mill Lane, lot A-107" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-107/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-107" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-108/v/1> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.registry.tellaria.example/baunit/B-108> ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_BAUnit.name "Mill Lane, lot A-108" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-108/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-108" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0005/v/1> a geojson:Feature,
        part1:LA_Right ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0005> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-06> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0005" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2021-0310> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2021-0310> ;
    part1:VersionedObject.beginLifespanVersion "2021-10-11T09:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.endLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0006/v/1> a geojson:Feature,
        part1:LA_Restriction ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0006> ;
    part1:LA_RRR.description "Right of way along the footpath to A-105" ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-15> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0006" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_Restriction.partyRequired true ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:VersionedObject.beginLifespanVersion "2004-03-08T11:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.endLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0014/v/1> a geojson:Feature,
        part1:LA_Right ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0014> ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/rrr/R-0005> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-06> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0014" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-107> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0015/v/1> a geojson:Feature,
        part1:LA_Right ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0015> ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/rrr/R-0005> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-06> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0015" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-108> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0016/v/1> a geojson:Feature,
        part1:LA_Restriction ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0016> ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/rrr/R-0006> ;
    part1:LA_RRR.description "Right of way along the footpath to A-105" ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-15> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0016" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-108> ;
    part1:LA_Restriction.partyRequired true ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/source/D-2027-0240> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2027-07-01T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2027-07-01T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2027-0240" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.registry.tellaria.example/baunit/B-104/v/1>,
        <https://id.registry.tellaria.example/baunit/B-107/v/1>,
        <https://id.registry.tellaria.example/baunit/B-108/v/1>,
        <https://id.registry.tellaria.example/rrr/R-0005/v/1>,
        <https://id.registry.tellaria.example/rrr/R-0006/v/1>,
        <https://id.registry.tellaria.example/rrr/R-0014/v/1>,
        <https://id.registry.tellaria.example/rrr/R-0015/v/1>,
        <https://id.registry.tellaria.example/rrr/R-0016/v/1>,
        <https://id.registry.tellaria.example/source/D-2027-0240> .


```


### E4 Discharge of the Okafor mortgage: change set of the Registry
The versions that event E4 started or ended in the Registry.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/M-2027-0305",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2027-0305"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-09-01T09:00:00Z",
        "recordation": "2027-09-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Mortgage",
      "id": "https://id.registry.tellaria.example/rrr/R-0003",
      "versionId": "https://id.registry.tellaria.example/rrr/R-0003/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0003"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "amount": {
          "value": 240000,
          "currency": "EUR"
        },
        "interestRate": 2.9,
        "ranking": 1,
        "mortgageType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment",
        "right": [
          "https://id.registry.tellaria.example/rrr/R-0002"
        ],
        "party": "https://id.registry.tellaria.example/party/P-04",
        "unit": "https://id.registry.tellaria.example/baunit/B-102",
        "source": [
          "https://id.registry.tellaria.example/source/M-2018-0234"
        ],
        "beginLifespanVersion": "2018-06-12T09:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
        "endLifespanVersion": "2027-09-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/M-2027-0305"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.registry.tellaria.example/source/M-2027-0305",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2027-0305"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-09-01T09:00:00Z",
        "LA_Source.recordation": "2027-09-01T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0003/v/1",
      "@type": [
        "Feature",
        "LA_Mortgage"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/rrr/R-0003"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0003"
        },
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "LA_Mortgage.amount": {
          "value": 240000,
          "currency": "EUR"
        },
        "LA_Mortgage.interestRate": 2.9,
        "LA_Mortgage.ranking": 1,
        "LA_Mortgage.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment",
        "LA_Mortgage.right": [
          "https://id.registry.tellaria.example/rrr/R-0002"
        ],
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-04",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/M-2018-0234"
        ],
        "VersionedObject.beginLifespanVersion": "2018-06-12T09:30:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
        "VersionedObject.endLifespanVersion": "2027-09-01T09:00:00Z",
        "VersionedObject.endEvent": "https://id.registry.tellaria.example/source/M-2027-0305"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0003/v/1> a geojson:Feature,
        part2:LA_Mortgage ;
    dct:isVersionOf <https://id.registry.tellaria.example/rrr/R-0003> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-04> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0003" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:30:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.registry.tellaria.example/source/M-2027-0305> ;
    part1:VersionedObject.endLifespanVersion "2027-09-01T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_Mortgage.amount [ rdf:value 240000 ;
            schema:currency "EUR" ] ;
    part2:LA_Mortgage.interestRate 2.9e+00 ;
    part2:LA_Mortgage.ranking 1 ;
    part2:LA_Mortgage.right <https://id.registry.tellaria.example/rrr/R-0002> ;
    part2:LA_Mortgage.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment> .

<https://id.registry.tellaria.example/source/M-2027-0305> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ;
    part1:LA_Source.acceptance "2027-09-01T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2027-09-01T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "M-2027-0305" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.registry.tellaria.example/rrr/R-0003/v/1>,
        <https://id.registry.tellaria.example/source/M-2027-0305> .


```


### E5 Heritage zone: change set of the Municipality
The versions that event E5 started or ended in the Municipality.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.ashford.tellaria.example/decision/DEC-2027-11",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.ashford.tellaria.example/decision/",
          "localId": "DEC-2027-11"
        },
        "type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/municipalDecision",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-11-01T09:00:00Z",
        "recordation": "2027-11-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_SpatialUnit",
      "id": "https://id.ashford.tellaria.example/zone/HZ-01",
      "versionId": "https://id.ashford.tellaria.example/zone/HZ-01/v/1",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500076,
              5799998
            ],
            [
              500154,
              5799998
            ],
            [
              500154,
              5800052
            ],
            [
              500076,
              5800052
            ],
            [
              500076,
              5799998
            ]
          ]
        ]
      },
      "geometry": null,
      "time": null,
      "properties": {
        "suID": {
          "namespace": "https://id.ashford.tellaria.example/zone/",
          "localId": "HZ-01"
        },
        "label": "Mill Lane heritage zone",
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-11-01T09:00:00Z",
        "beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.ashford.tellaria.example/baunit/HZ-01",
      "versionId": "https://id.ashford.tellaria.example/baunit/HZ-01/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.ashford.tellaria.example/baunit/",
          "localId": "HZ-01"
        },
        "name": "Mill Lane heritage zone",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.ashford.tellaria.example/zone/HZ-01/v/1"
        ],
        "beginLifespanVersion": "2027-11-01T09:00:00Z",
        "beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Restriction",
      "id": "https://id.ashford.tellaria.example/restriction/HZ-01",
      "versionId": "https://id.ashford.tellaria.example/restriction/HZ-01/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.ashford.tellaria.example/restriction/",
          "localId": "HZ-01"
        },
        "type": "https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-05",
        "unit": "https://id.ashford.tellaria.example/baunit/HZ-01",
        "source": [
          "https://id.ashford.tellaria.example/decision/DEC-2027-11"
        ],
        "beginLifespanVersion": "2027-11-01T09:00:00Z",
        "beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.ashford.tellaria.example/decision/DEC-2027-11",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.ashford.tellaria.example/decision/",
          "localId": "DEC-2027-11"
        },
        "LA_AdministrativeSource.type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/municipalDecision",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-11-01T09:00:00Z",
        "LA_Source.recordation": "2027-11-01T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ]
      }
    },
    {
      "@id": "https://id.ashford.tellaria.example/zone/HZ-01/v/1",
      "@type": [
        "Feature",
        "LA_SpatialUnit"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.ashford.tellaria.example/zone/HZ-01"
      },
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.ashford.tellaria.example/zone/",
          "localId": "HZ-01"
        },
        "LA_SpatialUnit.label": "Mill Lane heritage zone",
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "2027-11-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500076,
              5799998
            ],
            [
              500154,
              5799998
            ],
            [
              500154,
              5800052
            ],
            [
              500076,
              5800052
            ],
            [
              500076,
              5799998
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.ashford.tellaria.example/baunit/HZ-01/v/1",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.ashford.tellaria.example/baunit/HZ-01"
      },
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.ashford.tellaria.example/baunit/",
          "localId": "HZ-01"
        },
        "LA_BAUnit.name": "Mill Lane heritage zone",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.ashford.tellaria.example/zone/HZ-01/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2027-11-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11"
      }
    },
    {
      "@id": "https://id.ashford.tellaria.example/restriction/HZ-01/v/1",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.ashford.tellaria.example/restriction/HZ-01"
      },
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.ashford.tellaria.example/restriction/",
          "localId": "HZ-01"
        },
        "LA_Restriction.type": "https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone",
        "LA_Restriction.partyRequired": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-05",
        "LA_RRR.unit": "https://id.ashford.tellaria.example/baunit/HZ-01",
        "LA_RRR.source": [
          "https://id.ashford.tellaria.example/decision/DEC-2027-11"
        ],
        "VersionedObject.beginLifespanVersion": "2027-11-01T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.ashford.tellaria.example/baunit/HZ-01/v/1> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.ashford.tellaria.example/baunit/HZ-01> ;
    part1:LA_BAUnit.name "Mill Lane heritage zone" ;
    part1:LA_BAUnit.su <https://id.ashford.tellaria.example/zone/HZ-01/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:VersionedObject.beginLifespanVersion "2027-11-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.ashford.tellaria.example/restriction/HZ-01/v/1> a geojson:Feature,
        part1:LA_Restriction ;
    dct:isVersionOf <https://id.ashford.tellaria.example/restriction/HZ-01> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-05> ;
    part1:LA_RRR.rID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/restriction/" ] ;
    part1:LA_RRR.source <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:LA_RRR.unit <https://id.ashford.tellaria.example/baunit/HZ-01> ;
    part1:LA_Restriction.partyRequired true ;
    part1:LA_Restriction.type <https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone> ;
    part1:VersionedObject.beginEvent <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:VersionedObject.beginLifespanVersion "2027-11-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.ashford.tellaria.example/zone/HZ-01/v/1> a geojson:Feature,
        part1:LA_SpatialUnit ;
    dct:isVersionOf <https://id.ashford.tellaria.example/zone/HZ-01> ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500076 5799998 ) ( 500154 5799998 ) ( 500154 5800052 ) ( 500076 5800052 ) ( 500076 5799998 ) ) ) ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "Mill Lane heritage zone" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/zone/" ] ;
    part1:VersionedObject.beginEvent <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:VersionedObject.beginLifespanVersion "2027-11-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.ashford.tellaria.example/decision/DEC-2027-11> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-05> ;
    part1:LA_AdministrativeSource.type <https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/municipalDecision> ;
    part1:LA_Source.acceptance "2027-11-01T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2027-11-01T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "DEC-2027-11" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/decision/" ] .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.ashford.tellaria.example/baunit/HZ-01/v/1>,
        <https://id.ashford.tellaria.example/decision/DEC-2027-11>,
        <https://id.ashford.tellaria.example/restriction/HZ-01/v/1>,
        <https://id.ashford.tellaria.example/zone/HZ-01/v/1> .


```


### E6 Boundary correction of the garden of 7 Mill Lane: change set of the Cadastre
The versions that event E6 started or ended in the Cadastre.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2027-0012"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-12-06T09:00:00Z",
        "recordation": "2027-12-06T09:00:00Z",
        "submission": "2027-11-22T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-109",
      "versionId": "https://id.cadastre.tellaria.example/spatialunit/A-109/v/1",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500130,
              5800030
            ],
            [
              500148,
              5800030
            ],
            [
              500148,
              5800046
            ],
            [
              500130,
              5800046
            ],
            [
              500130,
              5800030
            ]
          ]
        ]
      },
      "geometry": null,
      "time": null,
      "properties": {
        "suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-109"
        },
        "label": "A-109",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 288,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "endLifespanVersion": "2027-12-06T09:00:00Z",
        "endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-109",
      "versionId": "https://id.cadastre.tellaria.example/spatialunit/A-109/v/2",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500130,
              5800030
            ],
            [
              500148,
              5800030
            ],
            [
              500148,
              5800047.5
            ],
            [
              500130,
              5800047.5
            ],
            [
              500130,
              5800030
            ]
          ]
        ]
      },
      "geometry": null,
      "time": null,
      "properties": {
        "suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-109"
        },
        "label": "A-109",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 315,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-12-06T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2027-0012"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2027-12-06T09:00:00Z",
        "LA_Source.recordation": "2027-12-06T09:00:00Z",
        "LA_Source.submission": "2027-11-22T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-109/v/1",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.cadastre.tellaria.example/spatialunit/A-109"
      },
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-109"
        },
        "LA_SpatialUnit.label": "A-109",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 288,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "VersionedObject.endLifespanVersion": "2027-12-06T09:00:00Z",
        "VersionedObject.endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500130,
              5800030
            ],
            [
              500148,
              5800030
            ],
            [
              500148,
              5800046
            ],
            [
              500130,
              5800046
            ],
            [
              500130,
              5800030
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-109/v/2",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.cadastre.tellaria.example/spatialunit/A-109"
      },
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-109"
        },
        "LA_SpatialUnit.label": "A-109",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 315,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "2027-12-06T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500130,
              5800030
            ],
            [
              500148,
              5800030
            ],
            [
              500148,
              5800047.5
            ],
            [
              500130,
              5800047.5
            ],
            [
              500130,
              5800030
            ]
          ]
        ],
        "@type": "Polygon"
      }
    }
  ]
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

<https://id.cadastre.tellaria.example/spatialunit/A-109/v/1> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:isVersionOf <https://id.cadastre.tellaria.example/spatialunit/A-109> ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500130 5800030 ) ( 500148 5800030 ) ( 500148 5800046 ) ( 500130 5800046 ) ( 500130 5800030 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 288 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "A-109" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-109" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.cadastre.tellaria.example/spatialsource/S-2027-0012> ;
    part1:VersionedObject.endLifespanVersion "2027-12-06T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-109/v/2> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:isVersionOf <https://id.cadastre.tellaria.example/spatialunit/A-109> ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500130 5800030 ) ( 500148 5800030 ) ( 500148 5.800048e+06 ) ( 500130 5.800048e+06 ) ( 500130 5800030 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 315 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "A-109" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-109" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2027-0012> ;
    part1:VersionedObject.beginLifespanVersion "2027-12-06T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialsource/S-2027-0012> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2027-12-06T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2027-12-06T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2027-0012" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part1:LA_Source.submission "2027-11-22T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.cadastre.tellaria.example/spatialsource/S-2027-0012>,
        <https://id.cadastre.tellaria.example/spatialunit/A-109/v/1>,
        <https://id.cadastre.tellaria.example/spatialunit/A-109/v/2> .


```


### E6 Boundary correction of the garden of 7 Mill Lane: change set of the Registry
The versions that event E6 started or ended in the Registry.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-105",
      "versionId": "https://id.registry.tellaria.example/baunit/B-105/v/1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-105"
        },
        "name": "7 Mill Lane",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1",
          "https://id.cadastre.tellaria.example/spatialunit/A-109/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "endLifespanVersion": "2027-12-08T09:00:00Z",
        "endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-105",
      "versionId": "https://id.registry.tellaria.example/baunit/B-105/v/2",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-105"
        },
        "name": "7 Mill Lane",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1",
          "https://id.cadastre.tellaria.example/spatialunit/A-109/v/2"
        ],
        "beginLifespanVersion": "2027-12-08T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      }
    }
  ]
}

```

#### jsonld
```jsonld
{
  "@context": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld",
  "@type": "FeatureCollection",
  "features": [
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-105/v/1",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/baunit/B-105"
      },
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-105"
        },
        "LA_BAUnit.name": "7 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1",
          "https://id.cadastre.tellaria.example/spatialunit/A-109/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "VersionedObject.endLifespanVersion": "2027-12-08T09:00:00Z",
        "VersionedObject.endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-105/v/2",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "dct:isVersionOf": {
        "@id": "https://id.registry.tellaria.example/baunit/B-105"
      },
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-105"
        },
        "LA_BAUnit.name": "7 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1",
          "https://id.cadastre.tellaria.example/spatialunit/A-109/v/2"
        ],
        "VersionedObject.beginLifespanVersion": "2027-12-08T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix dct: <http://purl.org/dc/terms/> .
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/baunit/B-105/v/1> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.registry.tellaria.example/baunit/B-105> ;
    part1:LA_BAUnit.name "7 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-105/v/1>,
        <https://id.cadastre.tellaria.example/spatialunit/A-109/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-105" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.cadastre.tellaria.example/spatialsource/S-2027-0012> ;
    part1:VersionedObject.endLifespanVersion "2027-12-08T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-105/v/2> a geojson:Feature,
        part1:LA_BAUnit ;
    dct:isVersionOf <https://id.registry.tellaria.example/baunit/B-105> ;
    part1:LA_BAUnit.name "7 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-105/v/1>,
        <https://id.cadastre.tellaria.example/spatialunit/A-109/v/2> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-105" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2027-0012> ;
    part1:VersionedObject.beginLifespanVersion "2027-12-08T09:00:00+00:00"^^xsd:dateTime .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.registry.tellaria.example/baunit/B-105/v/1>,
        <https://id.registry.tellaria.example/baunit/B-105/v/2> .


```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: Tellaria feature collection
type: object
required:
- type
- features
properties:
  type:
    const: FeatureCollection
  coordRefSys:
    type: string
  features:
    type: array
    items:
      anyOf:
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/party/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/group-party/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/baunit/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/right/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/restriction/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/mortgage/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/responsibility/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/administrative-source/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/spatial-source/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/legal-space-parcel/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/legal-space-building-unit/schema.yaml
      - $ref: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/spatial-unit/schema.yaml
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.profiles.tellaria.feature-collection
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/schema.yaml)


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
    "properties": "@nest",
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
    "bbox": {
      "@container": "@list",
      "@id": "geojson:bbox"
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
    "LA_BAUnit": "part1:LA_BAUnit",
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
    "LA_RRR": "part1:LA_RRR",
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
    "LA_Restriction": "part1:LA_Restriction",
    "LA_Restriction.type": {
      "@id": "part1:LA_Restriction.type",
      "@type": "@id"
    },
    "LA_Restriction.partyRequired": "part1:LA_Restriction.partyRequired",
    "LA_Mortgage": "part2:LA_Mortgage",
    "value": "rdf:value",
    "currency": "schema:currency",
    "LA_Mortgage.amount": "part2:LA_Mortgage.amount",
    "LA_Mortgage.interestRate": "part2:LA_Mortgage.interestRate",
    "LA_Mortgage.ranking": "part2:LA_Mortgage.ranking",
    "LA_Mortgage.right": {
      "@id": "part2:LA_Mortgage.right",
      "@type": "@id"
    },
    "LA_Mortgage.type": {
      "@id": "part2:LA_Mortgage.type",
      "@type": "@id"
    },
    "LA_Responsibility": "part1:LA_Responsibility",
    "LA_Responsibility.type": {
      "@id": "part1:LA_Responsibility.type",
      "@type": "@id"
    },
    "LA_Source": "part1:LA_Source",
    "LA_Source.sID": "part1:LA_Source.sID",
    "LA_Source.availabilityStatus": {
      "@id": "part1:LA_Source.availabilityStatus",
      "@type": "@id"
    },
    "LA_Source.submission": {
      "@id": "part1:LA_Source.submission",
      "@type": "xsd:dateTime"
    },
    "LA_Source.acceptance": {
      "@id": "part1:LA_Source.acceptance",
      "@type": "xsd:dateTime"
    },
    "LA_Source.recordation": {
      "@id": "part1:LA_Source.recordation",
      "@type": "xsd:dateTime"
    },
    "LA_Source.lifeSpanStamp": {
      "@id": "part1:LA_Source.lifeSpanStamp",
      "@type": "xsd:dateTime"
    },
    "LA_Source.maintype": "part1:LA_Source.maintype",
    "LA_Source.extArchiveID": {
      "@id": "part1:LA_Source.extArchiveID",
      "@type": "@id"
    },
    "LA_Source.quality": "part1:LA_Source.quality",
    "LA_Source.source": "part1:LA_Source.source",
    "LA_AdministrativeSource": "part1:LA_AdministrativeSource",
    "LA_AdministrativeSource.type": {
      "@id": "part1:LA_AdministrativeSource.type",
      "@type": "@id"
    },
    "LA_AdministrativeSource.text": {
      "@id": "part1:LA_AdministrativeSource.text",
      "@type": "@id"
    },
    "LA_AdministrativeSource.rootOfTitle": "part1:LA_AdministrativeSource.rootOfTitle",
    "LA_AdministrativeSource.conveyancer": {
      "@id": "part1:LA_AdministrativeSource.conveyancer",
      "@type": "@id"
    },
    "LA_SpatialSource": "part2:LA_SpatialSource",
    "LA_SpatialSource.type": {
      "@id": "part2:LA_SpatialSource.type",
      "@type": "@id"
    },
    "LA_SpatialUnit": "part1:LA_SpatialUnit",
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
    "LA_LegalSpaceParcel": "part2:LA_LegalSpaceParcel",
    "LA_LegalSpaceParcel.type": {
      "@id": "part2:LA_LegalSpaceParcel.type",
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
    "geojson": "https://purl.org/geojson/vocab#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "oa": "http://www.w3.org/ns/oa#",
    "dct": "http://purl.org/dc/terms/",
    "owlTime": "http://www.w3.org/2006/time#",
    "time": "http://www.w3.org/2006/time#",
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
[context.jsonld](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/profiles/tellaria/feature-collection/context.jsonld)

## Sources

* [LADM Part 2 implementation example: scenario (Tellaria)](https://claude.ai/artifact/YFHrcWtScrNWtWETrVvL6E)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/profiles/tellaria/feature-collection`

