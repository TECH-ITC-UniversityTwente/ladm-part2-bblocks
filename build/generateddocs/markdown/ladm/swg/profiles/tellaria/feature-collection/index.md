
# Tellaria feature collection (Schema)

`ogc.ladm.swg.profiles.tellaria.feature-collection` *v0.1*

A collection of Tellaria objects: what one agency publishes, or the change set it sends after an event. Includes the rule that current ownership shares of a BAUnit add up to 1.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

The scenario datasets of Tellaria: the Registry and the Cadastre at baseline, the change set of each
agency for each event in 2027, and each agency's data at the end of 2027. Every feature must conform to
the Tellaria profile of its class.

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

### Registry at baseline
All objects held by the Registry on 1 January 2027.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-1998-0007",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-1998-0007"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2004-0118",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2004-0118"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T11:00:00Z",
        "recordation": "2004-03-08T11:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0560",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0560"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0561",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0561"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0562",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0562"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0563",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0563"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2012-0420",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2012-0420"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2012-02-06T09:00:00Z",
        "recordation": "2012-02-06T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2015-0101",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2015-0101"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2015-04-02T10:00:00Z",
        "recordation": "2015-04-02T10:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2018-0233",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2018-0233"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:00:00Z",
        "recordation": "2018-06-12T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/M-2018-0234",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2018-0234"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:30:00Z",
        "recordation": "2018-06-12T09:30:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2021-0310",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2021-0310"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2021-10-11T09:00:00Z",
        "recordation": "2021-10-11T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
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
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-02",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-02"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Ben Okafor",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "a2m8xd"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-03",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-03"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Clara Okafor",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "q9w4ne"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_GroupParty",
      "id": "https://id.registry.tellaria.example/party/G-01",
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
    },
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-4471"
          }
        ],
        "role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank"
        ],
        "beginLifespanVersion": "2018-06-12T09:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-05",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-05"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "name": "Ashford Municipality",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-0001"
          }
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-06",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-06"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "name": "Harbor Developments Ltd",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-7730"
          }
        ],
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-07",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-07"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Lena Novak",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "z5c1rt"
          }
        ],
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-08",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-08"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "name": "Mill Court Owners' Association",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-5120"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-09",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-09"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Farah Moreau",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "m0p7hs"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-10",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-10"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Gustav Tan",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "t3k6va"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-11",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-11"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Ines Iversen",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "i8r2gb"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-12",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-12"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Daniel Lindqvist",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "n6d1lw"
          }
        ],
        "role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#notary"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-13",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-13"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Esra Haddad",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "s4h9ey"
          }
        ],
        "role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#licensedSurveyor"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
      }
    },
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
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-101",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-101"
        },
        "name": "1 Mill Lane",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-101/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-102",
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
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-103",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-103"
        },
        "name": "Mill Lane park",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-103/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-104",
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
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-105",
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
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106"
        },
        "name": "Mill Court, parcel and common parts",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-106/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106-1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-1"
        },
        "name": "Mill Court 9A",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106-2",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-2"
        },
        "name": "Mill Court 9B",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106-3",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-3"
        },
        "name": "Mill Court 9C",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0001",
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
        "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101"
      }
    },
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
    },
    {
      "type": "Feature",
      "featureType": "LA_Mortgage",
      "id": "https://id.registry.tellaria.example/rrr/R-0003",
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
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0004",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0004"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-05",
        "unit": "https://id.registry.tellaria.example/baunit/B-103",
        "source": [
          "https://id.registry.tellaria.example/source/D-1998-0007"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0005",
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
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310"
      }
    },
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
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "unit": "https://id.registry.tellaria.example/baunit/B-104",
        "source": [
          "https://id.registry.tellaria.example/source/D-2004-0118"
        ],
        "beginLifespanVersion": "2004-03-08T11:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0007",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0007"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-07",
        "unit": "https://id.registry.tellaria.example/baunit/B-105",
        "source": [
          "https://id.registry.tellaria.example/source/D-2012-0420"
        ],
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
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
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0009",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0009"
        },
        "type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-10",
        "unit": "https://id.registry.tellaria.example/baunit/B-106-2",
        "source": [
          "https://id.registry.tellaria.example/source/D-2010-0562"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0010",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0010"
        },
        "type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-11",
        "unit": "https://id.registry.tellaria.example/baunit/B-106-3",
        "source": [
          "https://id.registry.tellaria.example/source/D-2010-0563"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Responsibility",
      "id": "https://id.registry.tellaria.example/rrr/R-0011",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0011"
        },
        "type": "https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance",
        "party": "https://id.registry.tellaria.example/party/P-08",
        "unit": "https://id.registry.tellaria.example/baunit/B-106",
        "source": [
          "https://id.registry.tellaria.example/source/D-2010-0560"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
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
      "@id": "https://id.registry.tellaria.example/source/D-1998-0007",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-1998-0007"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "1998-05-14T09:00:00Z",
        "LA_Source.recordation": "1998-05-14T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2004-0118",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2004-0118"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2004-03-08T11:00:00Z",
        "LA_Source.recordation": "2004-03-08T11:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0560",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0560"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0561",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0561"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0562",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0562"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0563",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0563"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2012-0420",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2012-0420"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2012-02-06T09:00:00Z",
        "LA_Source.recordation": "2012-02-06T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2015-0101",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2015-0101"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2015-04-02T10:00:00Z",
        "LA_Source.recordation": "2015-04-02T10:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2018-0233",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2018-0233"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2018-06-12T09:00:00Z",
        "LA_Source.recordation": "2018-06-12T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/M-2018-0234",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2018-0234"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2018-06-12T09:30:00Z",
        "LA_Source.recordation": "2018-06-12T09:30:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2021-0310",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2021-0310"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2021-10-11T09:00:00Z",
        "LA_Source.recordation": "2021-10-11T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-01",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-01"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Anna Berg",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "7f3k9q"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2015-04-02T10:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-02",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-02"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Ben Okafor",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "a2m8xd"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2018-06-12T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-03",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-03"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Clara Okafor",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "q9w4ne"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2018-06-12T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/G-01",
      "@type": [
        "Feature",
        "LA_GroupParty"
      ],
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
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-04",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-04"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Northbank Ltd",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-4471"
          }
        ],
        "LA_Party.role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank"
        ],
        "VersionedObject.beginLifespanVersion": "2018-06-12T09:30:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-05",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-05"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Ashford Municipality",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-0001"
          }
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-06",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-06"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Harbor Developments Ltd",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-7730"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2021-10-11T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-07",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-07"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Lena Novak",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "z5c1rt"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2012-02-06T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-08",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-08"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Mill Court Owners' Association",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-5120"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-09",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-09"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Farah Moreau",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "m0p7hs"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-10",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-10"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Gustav Tan",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "t3k6va"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-11",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-11"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Ines Iversen",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "i8r2gb"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-12",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-12"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Daniel Lindqvist",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "n6d1lw"
          }
        ],
        "LA_Party.role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#notary"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-13",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-13"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Esra Haddad",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "s4h9ey"
          }
        ],
        "LA_Party.role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#licensedSurveyor"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-15",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-15"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit",
        "LA_Party.name": "Owner of B-105",
        "LA_Party.unit": [
          "https://id.registry.tellaria.example/baunit/B-105"
        ],
        "VersionedObject.beginLifespanVersion": "2004-03-08T11:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-101",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-101"
        },
        "LA_BAUnit.name": "1 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-101/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-102",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-103",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-103"
        },
        "LA_BAUnit.name": "Mill Lane park",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-103/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-104",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-105",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-105"
        },
        "LA_BAUnit.name": "7 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106"
        },
        "LA_BAUnit.name": "Mill Court, parcel and common parts",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-106/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106-1",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-1"
        },
        "LA_BAUnit.name": "Mill Court 9A",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106-2",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-2"
        },
        "LA_BAUnit.name": "Mill Court 9B",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106-3",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-3"
        },
        "LA_BAUnit.name": "Mill Court 9C",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0001",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0002",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0003",
      "@type": [
        "Feature",
        "LA_Mortgage"
      ],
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
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0004",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0004"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-05",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-103",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-1998-0007"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0005",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0006",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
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
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0007",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0007"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-07",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-105",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2012-0420"
        ],
        "VersionedObject.beginLifespanVersion": "2012-02-06T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0008",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0009",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0009"
        },
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-10",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-2",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0562"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0010",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0010"
        },
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-11",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-3",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0563"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0011",
      "@type": [
        "Feature",
        "LA_Responsibility"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0011"
        },
        "LA_Responsibility.type": "https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance",
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-08",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0560"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/party/P-13> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "s4h9ey" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Esra Haddad" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-13" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.role <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#licensedSurveyor> ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0001> a geojson:Feature,
        part1:LA_Right ;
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
    part1:VersionedObject.beginLifespanVersion "2015-04-02T10:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0003> a geojson:Feature,
        part2:LA_Mortgage ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-04> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0003" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:30:00+00:00"^^xsd:dateTime ;
    part2:LA_Mortgage.amount [ rdf:value 240000 ;
            schema:currency "EUR" ] ;
    part2:LA_Mortgage.interestRate 2.9e+00 ;
    part2:LA_Mortgage.ranking 1 ;
    part2:LA_Mortgage.right <https://id.registry.tellaria.example/rrr/R-0002> ;
    part2:LA_Mortgage.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment> .

<https://id.registry.tellaria.example/rrr/R-0004> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-05> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0004" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-103> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0005> a geojson:Feature,
        part1:LA_Right ;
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
    part1:VersionedObject.beginLifespanVersion "2021-10-11T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0006> a geojson:Feature,
        part1:LA_Restriction ;
    part1:LA_RRR.description "Right of way along the footpath to A-105" ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-15> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0006" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_Restriction.partyRequired true ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:VersionedObject.beginLifespanVersion "2004-03-08T11:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0007> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-07> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0007" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2012-0420> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-105> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2012-0420> ;
    part1:VersionedObject.beginLifespanVersion "2012-02-06T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0008> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0009> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-10> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0009" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-2> ;
    part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0010> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-11> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0010" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-3> ;
    part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0011> a geojson:Feature,
        part1:LA_Responsibility ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-08> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0011" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106> ;
    part1:LA_Responsibility.type <https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-101> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "1 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-101/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-101" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-103> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Lane park" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-103/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-103" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court, parcel and common parts" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-106/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106-1> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court 9A" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106-1" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0561> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106-2> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court 9B" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106-2" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106-3> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court 9C" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106-3" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/G-01> a geojson:Feature,
        part1:LA_GroupParty ;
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

<https://id.registry.tellaria.example/party/P-02> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "a2m8xd" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Ben Okafor" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-02" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-03> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "q9w4ne" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Clara Okafor" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-03" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-04> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-4471" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Northbank Ltd" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-04" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.role <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank> ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:30:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-05> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-0001" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Ashford Municipality" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-05" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-06> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-7730" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Harbor Developments Ltd" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-06" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2021-0310> ;
    part1:VersionedObject.beginLifespanVersion "2021-10-11T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-07> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "z5c1rt" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Lena Novak" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-07" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2012-0420> ;
    part1:VersionedObject.beginLifespanVersion "2012-02-06T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-08> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-5120" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Mill Court Owners' Association" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-08" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-09> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "m0p7hs" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Farah Moreau" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-09" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0561> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-10> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "t3k6va" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Gustav Tan" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-10" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-11> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "i8r2gb" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Ines Iversen" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-11" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-15> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.name "Owner of B-105" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-15" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit> ;
    part1:LA_Party.unit <https://id.registry.tellaria.example/baunit/B-105> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:VersionedObject.beginLifespanVersion "2004-03-08T11:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0002> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/baunit/B-102> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "3 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-102/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-102" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-104> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Lane, lot A-104" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-104/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-104" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-105> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "7 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-105/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-105" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/source/D-2004-0118> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2004-03-08T11:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2004-03-08T11:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2004-0118" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2012-0420> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2012-02-06T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2012-02-06T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2012-0420" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2015-0101> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2015-04-02T10:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2015-04-02T10:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2015-0101" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2021-0310> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2021-10-11T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2021-10-11T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2021-0310" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/M-2018-0234> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ;
    part1:LA_Source.acceptance "2018-06-12T09:30:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2018-06-12T09:30:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "M-2018-0234" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2010-0560> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0560" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2010-0561> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0561" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2010-0562> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0562" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2010-0563> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0563" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2018-0233> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2018-06-12T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2018-06-12T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2018-0233" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-1998-0007> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-1998-0007" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/party/P-12> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "n6d1lw" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Daniel Lindqvist" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-12" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.role <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#notary> ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.registry.tellaria.example/baunit/B-101>,
        <https://id.registry.tellaria.example/baunit/B-102>,
        <https://id.registry.tellaria.example/baunit/B-103>,
        <https://id.registry.tellaria.example/baunit/B-104>,
        <https://id.registry.tellaria.example/baunit/B-105>,
        <https://id.registry.tellaria.example/baunit/B-106>,
        <https://id.registry.tellaria.example/baunit/B-106-1>,
        <https://id.registry.tellaria.example/baunit/B-106-2>,
        <https://id.registry.tellaria.example/baunit/B-106-3>,
        <https://id.registry.tellaria.example/party/G-01>,
        <https://id.registry.tellaria.example/party/P-01>,
        <https://id.registry.tellaria.example/party/P-02>,
        <https://id.registry.tellaria.example/party/P-03>,
        <https://id.registry.tellaria.example/party/P-04>,
        <https://id.registry.tellaria.example/party/P-05>,
        <https://id.registry.tellaria.example/party/P-06>,
        <https://id.registry.tellaria.example/party/P-07>,
        <https://id.registry.tellaria.example/party/P-08>,
        <https://id.registry.tellaria.example/party/P-09>,
        <https://id.registry.tellaria.example/party/P-10>,
        <https://id.registry.tellaria.example/party/P-11>,
        <https://id.registry.tellaria.example/party/P-12>,
        <https://id.registry.tellaria.example/party/P-13>,
        <https://id.registry.tellaria.example/party/P-15>,
        <https://id.registry.tellaria.example/rrr/R-0001>,
        <https://id.registry.tellaria.example/rrr/R-0002>,
        <https://id.registry.tellaria.example/rrr/R-0003>,
        <https://id.registry.tellaria.example/rrr/R-0004>,
        <https://id.registry.tellaria.example/rrr/R-0005>,
        <https://id.registry.tellaria.example/rrr/R-0006>,
        <https://id.registry.tellaria.example/rrr/R-0007>,
        <https://id.registry.tellaria.example/rrr/R-0008>,
        <https://id.registry.tellaria.example/rrr/R-0009>,
        <https://id.registry.tellaria.example/rrr/R-0010>,
        <https://id.registry.tellaria.example/rrr/R-0011>,
        <https://id.registry.tellaria.example/source/D-1998-0007>,
        <https://id.registry.tellaria.example/source/D-2004-0118>,
        <https://id.registry.tellaria.example/source/D-2010-0560>,
        <https://id.registry.tellaria.example/source/D-2010-0561>,
        <https://id.registry.tellaria.example/source/D-2010-0562>,
        <https://id.registry.tellaria.example/source/D-2010-0563>,
        <https://id.registry.tellaria.example/source/D-2012-0420>,
        <https://id.registry.tellaria.example/source/D-2015-0101>,
        <https://id.registry.tellaria.example/source/D-2018-0233>,
        <https://id.registry.tellaria.example/source/D-2021-0310>,
        <https://id.registry.tellaria.example/source/M-2018-0234> .


```


### Cadastre at baseline
All objects held by the Cadastre on 1 January 2027.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-1998-0031"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-2004-0009",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2004-0009"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T09:00:00Z",
        "recordation": "2004-03-08T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2010-0012"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-101",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500000,
              5800000
            ],
            [
              500018,
              5800000
            ],
            [
              500018,
              5800025
            ],
            [
              500000,
              5800025
            ],
            [
              500000,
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
          "localId": "A-101"
        },
        "label": "A-101",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 450,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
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
              500018,
              5800000
            ],
            [
              500038,
              5800000
            ],
            [
              500038,
              5800024
            ],
            [
              500018,
              5800024
            ],
            [
              500018,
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
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 480,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-3"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-103",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500038,
              5800000
            ],
            [
              500078,
              5800000
            ],
            [
              500078,
              5800030
            ],
            [
              500038,
              5800030
            ],
            [
              500038,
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
          "localId": "A-103"
        },
        "label": "A-103",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other"
        ],
        "area": [
          {
            "areaSize": 1200,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-104",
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
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-105",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500078,
              5800030
            ],
            [
              500104,
              5800030
            ],
            [
              500104,
              5800050
            ],
            [
              500078,
              5800050
            ],
            [
              500078,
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
          "localId": "A-105"
        },
        "label": "A-105",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 520,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-7"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-106",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500108,
              5800000
            ],
            [
              500152,
              5800000
            ],
            [
              500152,
              5800025
            ],
            [
              500108,
              5800025
            ],
            [
              500108,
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
          "localId": "A-106"
        },
        "label": "A-106",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 1100,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceBuildingUnit",
      "id": "https://id.cadastre.tellaria.example/spatialunit/U-106-1",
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
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceBuildingUnit",
      "id": "https://id.cadastre.tellaria.example/spatialunit/U-106-2",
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
          "localId": "U-106-2"
        },
        "label": "9B",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "area": [
          {
            "areaSize": 85,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-1",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9B"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9B",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceBuildingUnit",
      "id": "https://id.cadastre.tellaria.example/spatialunit/U-106-3",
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
          "localId": "U-106-3"
        },
        "label": "9C",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "area": [
          {
            "areaSize": 85,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-2",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9C"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9C",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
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
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-1998-0031"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "1998-05-14T09:00:00Z",
        "LA_Source.recordation": "1998-05-14T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-2004-0009",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2004-0009"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2004-03-08T09:00:00Z",
        "LA_Source.recordation": "2004-03-08T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2010-0012"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-101",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-101"
        },
        "LA_SpatialUnit.label": "A-101",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 450,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500000,
              5800000
            ],
            [
              500018,
              5800000
            ],
            [
              500018,
              5800025
            ],
            [
              500000,
              5800025
            ],
            [
              500000,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-102",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-102"
        },
        "LA_SpatialUnit.label": "A-102",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 480,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-3"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500018,
              5800000
            ],
            [
              500038,
              5800000
            ],
            [
              500038,
              5800024
            ],
            [
              500018,
              5800024
            ],
            [
              500018,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-103",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-103"
        },
        "LA_SpatialUnit.label": "A-103",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 1200,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500038,
              5800000
            ],
            [
              500078,
              5800000
            ],
            [
              500078,
              5800030
            ],
            [
              500038,
              5800030
            ],
            [
              500038,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-104",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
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
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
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
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-105",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-105"
        },
        "LA_SpatialUnit.label": "A-105",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 520,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-7"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500078,
              5800030
            ],
            [
              500104,
              5800030
            ],
            [
              500104,
              5800050
            ],
            [
              500078,
              5800050
            ],
            [
              500078,
              5800030
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-106",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-106"
        },
        "LA_SpatialUnit.label": "A-106",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 1100,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500108,
              5800000
            ],
            [
              500152,
              5800000
            ],
            [
              500152,
              5800025
            ],
            [
              500108,
              5800025
            ],
            [
              500108,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-1",
      "@type": [
        "Feature",
        "LA_LegalSpaceBuildingUnit"
      ],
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
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-2",
      "@type": [
        "Feature",
        "LA_LegalSpaceBuildingUnit"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "U-106-2"
        },
        "LA_SpatialUnit.label": "9B",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "LA_SpatialUnit.area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "LA_SpatialUnit.level": "https://id.cadastre.tellaria.example/level/L-106-1",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9B"
        ],
        "LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9B",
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
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-3",
      "@type": [
        "Feature",
        "LA_LegalSpaceBuildingUnit"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "U-106-3"
        },
        "LA_SpatialUnit.label": "9C",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "LA_SpatialUnit.area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "LA_SpatialUnit.level": "https://id.cadastre.tellaria.example/level/L-106-2",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9C"
        ],
        "LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9C",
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

<https://id.cadastre.tellaria.example/spatialsource/S-2004-0009> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2004-03-08T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2004-03-08T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2004-0009" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> .

<https://id.cadastre.tellaria.example/spatialunit/A-101> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500000 5800000 ) ( 500018 5800000 ) ( 500018 5800025 ) ( 500000 5800025 ) ( 500000 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 450 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-1> ;
    part1:LA_SpatialUnit.label "A-101" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-101" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-102> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500018 5800000 ) ( 500038 5800000 ) ( 500038 5800024 ) ( 500018 5800024 ) ( 500018 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 480 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-3> ;
    part1:LA_SpatialUnit.label "A-102" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-102" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-103> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500038 5800000 ) ( 500078 5800000 ) ( 500078 5800030 ) ( 500038 5800030 ) ( 500038 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 1200 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "A-103" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-103" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other> .

<https://id.cadastre.tellaria.example/spatialunit/A-104> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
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
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> .

<https://id.cadastre.tellaria.example/spatialunit/A-105> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500078 5800030 ) ( 500104 5800030 ) ( 500104 5800050 ) ( 500078 5800050 ) ( 500078 5800030 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 520 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-7> ;
    part1:LA_SpatialUnit.label "A-105" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-105" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-106> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500108 5800000 ) ( 500152 5800000 ) ( 500152 5800025 ) ( 500108 5800025 ) ( 500108 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 1100 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-9> ;
    part1:LA_SpatialUnit.label "A-106" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-106" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/U-106-1> a geojson:Feature,
        part2:LA_LegalSpaceBuildingUnit ;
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

<https://id.cadastre.tellaria.example/spatialunit/U-106-2> a geojson:Feature,
        part2:LA_LegalSpaceBuildingUnit ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500110 5800002 ) ( 500120 5800002 ) ( 500120 5.80001e+06 ) ( 500110 5.80001e+06 ) ( 500110 5800002 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 85 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-9B> ;
    part1:LA_SpatialUnit.label "9B" ;
    part1:LA_SpatialUnit.level <https://id.cadastre.tellaria.example/level/L-106-1> ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "U-106-2" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID <https://id.ashford.tellaria.example/building/MC-9B> ;
    part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> .

<https://id.cadastre.tellaria.example/spatialunit/U-106-3> a geojson:Feature,
        part2:LA_LegalSpaceBuildingUnit ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500110 5800002 ) ( 500120 5800002 ) ( 500120 5.80001e+06 ) ( 500110 5.80001e+06 ) ( 500110 5800002 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 85 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-9C> ;
    part1:LA_SpatialUnit.label "9C" ;
    part1:LA_SpatialUnit.level <https://id.cadastre.tellaria.example/level/L-106-2> ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "U-106-3" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID <https://id.ashford.tellaria.example/building/MC-9C> ;
    part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> .

<https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2010-0012" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> .

<https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-1998-0031" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031>,
        <https://id.cadastre.tellaria.example/spatialsource/S-2004-0009>,
        <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012>,
        <https://id.cadastre.tellaria.example/spatialunit/A-101>,
        <https://id.cadastre.tellaria.example/spatialunit/A-102>,
        <https://id.cadastre.tellaria.example/spatialunit/A-103>,
        <https://id.cadastre.tellaria.example/spatialunit/A-104>,
        <https://id.cadastre.tellaria.example/spatialunit/A-105>,
        <https://id.cadastre.tellaria.example/spatialunit/A-106>,
        <https://id.cadastre.tellaria.example/spatialunit/U-106-1>,
        <https://id.cadastre.tellaria.example/spatialunit/U-106-2>,
        <https://id.cadastre.tellaria.example/spatialunit/U-106-3> .


```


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
      "@id": "https://id.registry.tellaria.example/party/P-14",
      "@type": [
        "Feature",
        "LA_Party"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0001",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0012",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0001> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0012> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/party/P-14> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "r7j2ku" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Malik Rahman" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-14" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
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
    geojson:features <https://id.registry.tellaria.example/party/P-14>,
        <https://id.registry.tellaria.example/rrr/R-0001>,
        <https://id.registry.tellaria.example/rrr/R-0012>,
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0013",
      "@type": [
        "Feature",
        "LA_Mortgage"
      ],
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
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0013> a geojson:Feature,
        part2:LA_Mortgage ;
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
    geojson:features <https://id.registry.tellaria.example/rrr/R-0013>,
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
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-104",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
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
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-107",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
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
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-108",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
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

<https://id.cadastre.tellaria.example/spatialunit/A-104> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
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

<https://id.cadastre.tellaria.example/spatialunit/A-107> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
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

<https://id.cadastre.tellaria.example/spatialunit/A-108> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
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
        <https://id.cadastre.tellaria.example/spatialunit/A-104>,
        <https://id.cadastre.tellaria.example/spatialunit/A-107>,
        <https://id.cadastre.tellaria.example/spatialunit/A-108> .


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
      "@id": "https://id.registry.tellaria.example/baunit/B-104",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0005",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0006",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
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
      "@id": "https://id.registry.tellaria.example/baunit/B-107",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.registry.tellaria.example/baunit/B-108",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0014",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0015",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0016",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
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
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0014> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0015> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0016> a geojson:Feature,
        part1:LA_Restriction ;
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

<https://id.registry.tellaria.example/baunit/B-107> a geojson:Feature,
        part1:LA_BAUnit ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_BAUnit.name "Mill Lane, lot A-107" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-107/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-107" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0006> a geojson:Feature,
        part1:LA_Restriction ;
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

<https://id.registry.tellaria.example/baunit/B-108> a geojson:Feature,
        part1:LA_BAUnit ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_BAUnit.name "Mill Lane, lot A-108" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-108/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-108" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0005> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/baunit/B-104> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Lane, lot A-104" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-104/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-104" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.endLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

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
    geojson:features <https://id.registry.tellaria.example/baunit/B-104>,
        <https://id.registry.tellaria.example/baunit/B-107>,
        <https://id.registry.tellaria.example/baunit/B-108>,
        <https://id.registry.tellaria.example/rrr/R-0005>,
        <https://id.registry.tellaria.example/rrr/R-0006>,
        <https://id.registry.tellaria.example/rrr/R-0014>,
        <https://id.registry.tellaria.example/rrr/R-0015>,
        <https://id.registry.tellaria.example/rrr/R-0016>,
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0003",
      "@type": [
        "Feature",
        "LA_Mortgage"
      ],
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
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0003> a geojson:Feature,
        part2:LA_Mortgage ;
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
    geojson:features <https://id.registry.tellaria.example/rrr/R-0003>,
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
      "@id": "https://id.ashford.tellaria.example/zone/HZ-01",
      "@type": [
        "Feature",
        "LA_SpatialUnit"
      ],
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
      "@id": "https://id.ashford.tellaria.example/baunit/HZ-01",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.ashford.tellaria.example/restriction/HZ-01",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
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

<https://id.ashford.tellaria.example/restriction/HZ-01> a geojson:Feature,
        part1:LA_Restriction ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-05> ;
    part1:LA_RRR.rID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/restriction/" ] ;
    part1:LA_RRR.source <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:LA_RRR.unit <https://id.ashford.tellaria.example/baunit/HZ-01> ;
    part1:LA_Restriction.partyRequired true ;
    part1:LA_Restriction.type <https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone> ;
    part1:VersionedObject.beginEvent <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:VersionedObject.beginLifespanVersion "2027-11-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.ashford.tellaria.example/zone/HZ-01> a geojson:Feature,
        part1:LA_SpatialUnit ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500076 5799998 ) ( 500154 5799998 ) ( 500154 5800052 ) ( 500076 5800052 ) ( 500076 5799998 ) ) ) ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "Mill Lane heritage zone" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/zone/" ] ;
    part1:VersionedObject.beginEvent <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:VersionedObject.beginLifespanVersion "2027-11-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.ashford.tellaria.example/baunit/HZ-01> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Lane heritage zone" ;
    part1:LA_BAUnit.su <https://id.ashford.tellaria.example/zone/HZ-01/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/baunit/" ] ;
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
    geojson:features <https://id.ashford.tellaria.example/baunit/HZ-01>,
        <https://id.ashford.tellaria.example/decision/DEC-2027-11>,
        <https://id.ashford.tellaria.example/restriction/HZ-01>,
        <https://id.ashford.tellaria.example/zone/HZ-01> .


```


### Registry after E5
All objects and versions held by the Registry at the end of 2027.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-1998-0007",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-1998-0007"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2004-0118",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2004-0118"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T11:00:00Z",
        "recordation": "2004-03-08T11:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0560",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0560"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0561",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0561"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0562",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0562"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2010-0563",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0563"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2012-0420",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2012-0420"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2012-02-06T09:00:00Z",
        "recordation": "2012-02-06T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2015-0101",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2015-0101"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2015-04-02T10:00:00Z",
        "recordation": "2015-04-02T10:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2018-0233",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2018-0233"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:00:00Z",
        "recordation": "2018-06-12T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/M-2018-0234",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2018-0234"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:30:00Z",
        "recordation": "2018-06-12T09:30:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_AdministrativeSource",
      "id": "https://id.registry.tellaria.example/source/D-2021-0310",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2021-0310"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2021-10-11T09:00:00Z",
        "recordation": "2021-10-11T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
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
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-02",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-02"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Ben Okafor",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "a2m8xd"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-03",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-03"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Clara Okafor",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "q9w4ne"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_GroupParty",
      "id": "https://id.registry.tellaria.example/party/G-01",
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
    },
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-4471"
          }
        ],
        "role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank"
        ],
        "beginLifespanVersion": "2018-06-12T09:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-05",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-05"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "name": "Ashford Municipality",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-0001"
          }
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-06",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-06"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "name": "Harbor Developments Ltd",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-7730"
          }
        ],
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-07",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-07"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Lena Novak",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "z5c1rt"
          }
        ],
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-08",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-08"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "name": "Mill Court Owners' Association",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-5120"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-09",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-09"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Farah Moreau",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "m0p7hs"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-10",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-10"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Gustav Tan",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "t3k6va"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-11",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-11"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Ines Iversen",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "i8r2gb"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-12",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-12"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Daniel Lindqvist",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "n6d1lw"
          }
        ],
        "role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#notary"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Party",
      "id": "https://id.registry.tellaria.example/party/P-13",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-13"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "name": "Esra Haddad",
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "s4h9ey"
          }
        ],
        "role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#licensedSurveyor"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
      }
    },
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
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-101",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-101"
        },
        "name": "1 Mill Lane",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-101/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-102",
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
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-103",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-103"
        },
        "name": "Mill Lane park",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-103/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-104",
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
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-105",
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
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106"
        },
        "name": "Mill Court, parcel and common parts",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-106/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106-1",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-1"
        },
        "name": "Mill Court 9A",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106-2",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-2"
        },
        "name": "Mill Court 9B",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_BAUnit",
      "id": "https://id.registry.tellaria.example/baunit/B-106-3",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-3"
        },
        "name": "Mill Court 9C",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0001",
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
      "id": "https://id.registry.tellaria.example/rrr/R-0002",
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
    },
    {
      "type": "Feature",
      "featureType": "LA_Mortgage",
      "id": "https://id.registry.tellaria.example/rrr/R-0003",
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
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0004",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0004"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-05",
        "unit": "https://id.registry.tellaria.example/baunit/B-103",
        "source": [
          "https://id.registry.tellaria.example/source/D-1998-0007"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0005",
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
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0007",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0007"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-07",
        "unit": "https://id.registry.tellaria.example/baunit/B-105",
        "source": [
          "https://id.registry.tellaria.example/source/D-2012-0420"
        ],
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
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
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0009",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0009"
        },
        "type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-10",
        "unit": "https://id.registry.tellaria.example/baunit/B-106-2",
        "source": [
          "https://id.registry.tellaria.example/source/D-2010-0562"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Right",
      "id": "https://id.registry.tellaria.example/rrr/R-0010",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0010"
        },
        "type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-11",
        "unit": "https://id.registry.tellaria.example/baunit/B-106-3",
        "source": [
          "https://id.registry.tellaria.example/source/D-2010-0563"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_Responsibility",
      "id": "https://id.registry.tellaria.example/rrr/R-0011",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0011"
        },
        "type": "https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance",
        "party": "https://id.registry.tellaria.example/party/P-08",
        "unit": "https://id.registry.tellaria.example/baunit/B-106",
        "source": [
          "https://id.registry.tellaria.example/source/D-2010-0560"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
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
      "id": "https://id.registry.tellaria.example/rrr/R-0012",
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
    },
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
    },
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
      "id": "https://id.registry.tellaria.example/baunit/B-107",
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
    },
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
      "@id": "https://id.registry.tellaria.example/source/D-1998-0007",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-1998-0007"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "1998-05-14T09:00:00Z",
        "LA_Source.recordation": "1998-05-14T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2004-0118",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2004-0118"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2004-03-08T11:00:00Z",
        "LA_Source.recordation": "2004-03-08T11:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0560",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0560"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0561",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0561"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0562",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0562"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2010-0563",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2010-0563"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2012-0420",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2012-0420"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2012-02-06T09:00:00Z",
        "LA_Source.recordation": "2012-02-06T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2015-0101",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2015-0101"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2015-04-02T10:00:00Z",
        "LA_Source.recordation": "2015-04-02T10:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2018-0233",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2018-0233"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2018-06-12T09:00:00Z",
        "LA_Source.recordation": "2018-06-12T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/M-2018-0234",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "M-2018-0234"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2018-06-12T09:30:00Z",
        "LA_Source.recordation": "2018-06-12T09:30:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/source/D-2021-0310",
      "@type": [
        "Feature",
        "LA_AdministrativeSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.registry.tellaria.example/source/",
          "localId": "D-2021-0310"
        },
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2021-10-11T09:00:00Z",
        "LA_Source.recordation": "2021-10-11T09:00:00Z",
        "LA_Source.maintype": "documentDigital",
        "LA_AdministrativeSource.conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ]
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-01",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-01"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Anna Berg",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "7f3k9q"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2015-04-02T10:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-02",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-02"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Ben Okafor",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "a2m8xd"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2018-06-12T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-03",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-03"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Clara Okafor",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "q9w4ne"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2018-06-12T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/G-01",
      "@type": [
        "Feature",
        "LA_GroupParty"
      ],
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
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-04",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-04"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Northbank Ltd",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-4471"
          }
        ],
        "LA_Party.role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank"
        ],
        "VersionedObject.beginLifespanVersion": "2018-06-12T09:30:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-05",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-05"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Ashford Municipality",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-0001"
          }
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-06",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-06"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Harbor Developments Ltd",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-7730"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2021-10-11T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-07",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-07"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Lena Novak",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "z5c1rt"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2012-02-06T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-08",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-08"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson",
        "LA_Party.name": "Mill Court Owners' Association",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-5120"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-09",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-09"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Farah Moreau",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "m0p7hs"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-10",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-10"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Gustav Tan",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "t3k6va"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-11",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-11"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Ines Iversen",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "i8r2gb"
          }
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-12",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-12"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Daniel Lindqvist",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "n6d1lw"
          }
        ],
        "LA_Party.role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#notary"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-13",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-13"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson",
        "LA_Party.name": "Esra Haddad",
        "LA_Party.extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "s4h9ey"
          }
        ],
        "LA_Party.role": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#licensedSurveyor"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/party/P-15",
      "@type": [
        "Feature",
        "LA_Party"
      ],
      "properties": {
        "LA_Party.pID": {
          "namespace": "https://id.registry.tellaria.example/party/",
          "localId": "P-15"
        },
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit",
        "LA_Party.name": "Owner of B-105",
        "LA_Party.unit": [
          "https://id.registry.tellaria.example/baunit/B-105"
        ],
        "VersionedObject.beginLifespanVersion": "2004-03-08T11:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-101",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-101"
        },
        "LA_BAUnit.name": "1 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-101/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-102",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-103",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-103"
        },
        "LA_BAUnit.name": "Mill Lane park",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-103/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-104",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.registry.tellaria.example/baunit/B-105",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-105"
        },
        "LA_BAUnit.name": "7 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106"
        },
        "LA_BAUnit.name": "Mill Court, parcel and common parts",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-106/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106-1",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-1"
        },
        "LA_BAUnit.name": "Mill Court 9A",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106-2",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-2"
        },
        "LA_BAUnit.name": "Mill Court 9B",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/baunit/B-106-3",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
      "properties": {
        "LA_BAUnit.uID": {
          "namespace": "https://id.registry.tellaria.example/baunit/",
          "localId": "B-106-3"
        },
        "LA_BAUnit.name": "Mill Court 9C",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit",
        "LA_BAUnit.su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0001",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0002",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0003",
      "@type": [
        "Feature",
        "LA_Mortgage"
      ],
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
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0004",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0004"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-05",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-103",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-1998-0007"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0005",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0006",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0007",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0007"
        },
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-07",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-105",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2012-0420"
        ],
        "VersionedObject.beginLifespanVersion": "2012-02-06T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0008",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0009",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0009"
        },
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-10",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-2",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0562"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0010",
      "@type": [
        "Feature",
        "LA_Right"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0010"
        },
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.share": {
          "numerator": 1,
          "denominator": 1
        },
        "LA_RRR.shareCheck": true,
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-11",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-3",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0563"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563"
      }
    },
    {
      "@id": "https://id.registry.tellaria.example/rrr/R-0011",
      "@type": [
        "Feature",
        "LA_Responsibility"
      ],
      "properties": {
        "LA_RRR.rID": {
          "namespace": "https://id.registry.tellaria.example/rrr/",
          "localId": "R-0011"
        },
        "LA_Responsibility.type": "https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance",
        "LA_RRR.party": "https://id.registry.tellaria.example/party/P-08",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0560"
        ],
        "VersionedObject.beginLifespanVersion": "2010-09-20T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560"
      }
    },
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
      "@id": "https://id.registry.tellaria.example/party/P-14",
      "@type": [
        "Feature",
        "LA_Party"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0012",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
    },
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0013",
      "@type": [
        "Feature",
        "LA_Mortgage"
      ],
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
    },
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
      "@id": "https://id.registry.tellaria.example/baunit/B-107",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.registry.tellaria.example/baunit/B-108",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0014",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0015",
      "@type": [
        "Feature",
        "LA_Right"
      ],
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
      "@id": "https://id.registry.tellaria.example/rrr/R-0016",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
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
    },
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
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix schema: <https://schema.org/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/party/P-13> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "s4h9ey" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Esra Haddad" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-13" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.role <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#licensedSurveyor> ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0001> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0003> a geojson:Feature,
        part2:LA_Mortgage ;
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

<https://id.registry.tellaria.example/rrr/R-0004> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-05> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0004" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-103> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0007> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-07> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0007" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2012-0420> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-105> ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2012-0420> ;
    part1:VersionedObject.beginLifespanVersion "2012-02-06T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0008> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0009> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-10> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0009" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-2> ;
    part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0010> a geojson:Feature,
        part1:LA_Right ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-11> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0010" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.share [ part1:Fraction.denominator 1 ;
            part1:Fraction.numerator 1 ] ;
    part1:LA_RRR.shareCheck true ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-3> ;
    part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0011> a geojson:Feature,
        part1:LA_Responsibility ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-08> ;
    part1:LA_RRR.rID [ part1:Oid.localId "R-0011" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/rrr/" ] ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106> ;
    part1:LA_Responsibility.type <https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0013> a geojson:Feature,
        part2:LA_Mortgage ;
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

<https://id.registry.tellaria.example/rrr/R-0014> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0015> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0016> a geojson:Feature,
        part1:LA_Restriction ;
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

<https://id.registry.tellaria.example/baunit/B-103> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Lane park" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-103/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-103" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court, parcel and common parts" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-106/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106-1> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court 9A" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106-1" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0561> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106-2> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court 9B" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106-2" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-106-3> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Court 9C" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-106-3" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-107> a geojson:Feature,
        part1:LA_BAUnit ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_BAUnit.name "Mill Lane, lot A-107" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-107/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-107" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/G-01> a geojson:Feature,
        part1:LA_GroupParty ;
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

<https://id.registry.tellaria.example/party/P-02> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "a2m8xd" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Ben Okafor" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-02" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-03> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "q9w4ne" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Clara Okafor" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-03" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-05> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-0001" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Ashford Municipality" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-05" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-07> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "z5c1rt" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Lena Novak" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-07" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2012-0420> ;
    part1:VersionedObject.beginLifespanVersion "2012-02-06T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-08> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-5120" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Mill Court Owners' Association" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-08" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0560> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-09> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "m0p7hs" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Farah Moreau" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-09" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0561> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-10> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "t3k6va" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Gustav Tan" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-10" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0562> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-11> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "i8r2gb" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Ines Iversen" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-11" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2010-0563> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-14> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "r7j2ku" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Malik Rahman" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-14" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0101> ;
    part1:VersionedObject.beginLifespanVersion "2027-03-15T10:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0002> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/rrr/R-0006> a geojson:Feature,
        part1:LA_Restriction ;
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

<https://id.registry.tellaria.example/rrr/R-0012> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/baunit/B-102> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "3 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-102/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-102" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-105> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "7 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-105/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-105" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/baunit/B-108> a geojson:Feature,
        part1:LA_BAUnit ;
    prov:wasDerivedFrom <https://id.registry.tellaria.example/baunit/B-104> ;
    part1:LA_BAUnit.name "Mill Lane, lot A-108" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-108/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-108" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.beginLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-04> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-4471" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Northbank Ltd" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-04" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.role <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#bank> ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:30:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-15> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.name "Owner of B-105" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-15" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit> ;
    part1:LA_Party.unit <https://id.registry.tellaria.example/baunit/B-105> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2004-0118> ;
    part1:VersionedObject.beginLifespanVersion "2004-03-08T11:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/rrr/R-0005> a geojson:Feature,
        part1:LA_Right ;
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

<https://id.registry.tellaria.example/baunit/B-101> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "1 Mill Lane" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-101/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-101" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/party/P-06> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "org-7730" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Harbor Developments Ltd" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-06" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2021-0310> ;
    part1:VersionedObject.beginLifespanVersion "2021-10-11T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/source/D-2004-0118> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2004-03-08T11:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2004-03-08T11:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2004-0118" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2012-0420> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2012-02-06T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2012-02-06T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2012-0420" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2015-0101> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2015-04-02T10:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2015-04-02T10:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2015-0101" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2021-0310> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2021-10-11T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2021-10-11T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2021-0310" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/M-2018-0234> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ;
    part1:LA_Source.acceptance "2018-06-12T09:30:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2018-06-12T09:30:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "M-2018-0234" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/baunit/B-104> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Lane, lot A-104" ;
    part1:LA_BAUnit.su <https://id.cadastre.tellaria.example/spatialunit/A-104/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "B-104" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/baunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:VersionedObject.endEvent <https://id.registry.tellaria.example/source/D-2027-0240> ;
    part1:VersionedObject.endLifespanVersion "2027-07-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.registry.tellaria.example/source/D-2010-0560> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0560" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2010-0561> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0561" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2010-0562> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0562" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-2010-0563> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2010-0563" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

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

<https://id.registry.tellaria.example/source/D-2018-0233> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "2018-06-12T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "2018-06-12T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-2018-0233" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

<https://id.registry.tellaria.example/source/D-1998-0007> a geojson:Feature,
        part1:LA_AdministrativeSource ;
    part1:LA_AdministrativeSource.conveyancer <https://id.registry.tellaria.example/party/P-12> ;
    part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ;
    part1:LA_Source.acceptance "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.maintype "documentDigital" ;
    part1:LA_Source.recordation "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "D-1998-0007" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/source/" ] .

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

<https://id.registry.tellaria.example/party/P-12> a geojson:Feature,
        part1:LA_Party ;
    part1:LA_Party.extPID [ part1:Oid.localId "n6d1lw" ;
            part1:Oid.namespace "https://id.persons.tellaria.example/" ] ;
    part1:LA_Party.name "Daniel Lindqvist" ;
    part1:LA_Party.pID [ part1:Oid.localId "P-12" ;
            part1:Oid.namespace "https://id.registry.tellaria.example/party/" ] ;
    part1:LA_Party.role <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyRoleType#notary> ;
    part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-1998-0007> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.registry.tellaria.example/baunit/B-101>,
        <https://id.registry.tellaria.example/baunit/B-102>,
        <https://id.registry.tellaria.example/baunit/B-103>,
        <https://id.registry.tellaria.example/baunit/B-104>,
        <https://id.registry.tellaria.example/baunit/B-105>,
        <https://id.registry.tellaria.example/baunit/B-106>,
        <https://id.registry.tellaria.example/baunit/B-106-1>,
        <https://id.registry.tellaria.example/baunit/B-106-2>,
        <https://id.registry.tellaria.example/baunit/B-106-3>,
        <https://id.registry.tellaria.example/baunit/B-107>,
        <https://id.registry.tellaria.example/baunit/B-108>,
        <https://id.registry.tellaria.example/party/G-01>,
        <https://id.registry.tellaria.example/party/P-01>,
        <https://id.registry.tellaria.example/party/P-02>,
        <https://id.registry.tellaria.example/party/P-03>,
        <https://id.registry.tellaria.example/party/P-04>,
        <https://id.registry.tellaria.example/party/P-05>,
        <https://id.registry.tellaria.example/party/P-06>,
        <https://id.registry.tellaria.example/party/P-07>,
        <https://id.registry.tellaria.example/party/P-08>,
        <https://id.registry.tellaria.example/party/P-09>,
        <https://id.registry.tellaria.example/party/P-10>,
        <https://id.registry.tellaria.example/party/P-11>,
        <https://id.registry.tellaria.example/party/P-12>,
        <https://id.registry.tellaria.example/party/P-13>,
        <https://id.registry.tellaria.example/party/P-14>,
        <https://id.registry.tellaria.example/party/P-15>,
        <https://id.registry.tellaria.example/rrr/R-0001>,
        <https://id.registry.tellaria.example/rrr/R-0002>,
        <https://id.registry.tellaria.example/rrr/R-0003>,
        <https://id.registry.tellaria.example/rrr/R-0004>,
        <https://id.registry.tellaria.example/rrr/R-0005>,
        <https://id.registry.tellaria.example/rrr/R-0006>,
        <https://id.registry.tellaria.example/rrr/R-0007>,
        <https://id.registry.tellaria.example/rrr/R-0008>,
        <https://id.registry.tellaria.example/rrr/R-0009>,
        <https://id.registry.tellaria.example/rrr/R-0010>,
        <https://id.registry.tellaria.example/rrr/R-0011>,
        <https://id.registry.tellaria.example/rrr/R-0012>,
        <https://id.registry.tellaria.example/rrr/R-0013>,
        <https://id.registry.tellaria.example/rrr/R-0014>,
        <https://id.registry.tellaria.example/rrr/R-0015>,
        <https://id.registry.tellaria.example/rrr/R-0016>,
        <https://id.registry.tellaria.example/source/D-1998-0007>,
        <https://id.registry.tellaria.example/source/D-2004-0118>,
        <https://id.registry.tellaria.example/source/D-2010-0560>,
        <https://id.registry.tellaria.example/source/D-2010-0561>,
        <https://id.registry.tellaria.example/source/D-2010-0562>,
        <https://id.registry.tellaria.example/source/D-2010-0563>,
        <https://id.registry.tellaria.example/source/D-2012-0420>,
        <https://id.registry.tellaria.example/source/D-2015-0101>,
        <https://id.registry.tellaria.example/source/D-2018-0233>,
        <https://id.registry.tellaria.example/source/D-2021-0310>,
        <https://id.registry.tellaria.example/source/D-2027-0101>,
        <https://id.registry.tellaria.example/source/D-2027-0240>,
        <https://id.registry.tellaria.example/source/M-2018-0234>,
        <https://id.registry.tellaria.example/source/M-2027-0102>,
        <https://id.registry.tellaria.example/source/M-2027-0305> .


```


### Cadastre after E5
All objects and versions held by the Cadastre at the end of 2027.
#### json
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-1998-0031"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-2004-0009",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2004-0009"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T09:00:00Z",
        "recordation": "2004-03-08T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_SpatialSource",
      "id": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
      "geometry": null,
      "place": null,
      "time": null,
      "properties": {
        "sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2010-0012"
        },
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-101",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500000,
              5800000
            ],
            [
              500018,
              5800000
            ],
            [
              500018,
              5800025
            ],
            [
              500000,
              5800025
            ],
            [
              500000,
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
          "localId": "A-101"
        },
        "label": "A-101",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 450,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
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
              500018,
              5800000
            ],
            [
              500038,
              5800000
            ],
            [
              500038,
              5800024
            ],
            [
              500018,
              5800024
            ],
            [
              500018,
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
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 480,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-3"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-103",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500038,
              5800000
            ],
            [
              500078,
              5800000
            ],
            [
              500078,
              5800030
            ],
            [
              500038,
              5800030
            ],
            [
              500038,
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
          "localId": "A-103"
        },
        "label": "A-103",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other"
        ],
        "area": [
          {
            "areaSize": 1200,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-104",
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
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-105",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500078,
              5800030
            ],
            [
              500104,
              5800030
            ],
            [
              500104,
              5800050
            ],
            [
              500078,
              5800050
            ],
            [
              500078,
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
          "localId": "A-105"
        },
        "label": "A-105",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 520,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-7"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceParcel",
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-106",
      "coordRefSys": "http://www.opengis.net/def/crs/EPSG/0/25832",
      "place": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              500108,
              5800000
            ],
            [
              500152,
              5800000
            ],
            [
              500152,
              5800025
            ],
            [
              500108,
              5800025
            ],
            [
              500108,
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
          "localId": "A-106"
        },
        "label": "A-106",
        "type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "area": [
          {
            "areaSize": 1100,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceBuildingUnit",
      "id": "https://id.cadastre.tellaria.example/spatialunit/U-106-1",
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
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceBuildingUnit",
      "id": "https://id.cadastre.tellaria.example/spatialunit/U-106-2",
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
          "localId": "U-106-2"
        },
        "label": "9B",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "area": [
          {
            "areaSize": 85,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-1",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9B"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9B",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
      }
    },
    {
      "type": "Feature",
      "featureType": "LA_LegalSpaceBuildingUnit",
      "id": "https://id.cadastre.tellaria.example/spatialunit/U-106-3",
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
          "localId": "U-106-3"
        },
        "label": "9C",
        "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "area": [
          {
            "areaSize": 85,
            "type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-2",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9C"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9C",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012"
      }
    },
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
      "id": "https://id.cadastre.tellaria.example/spatialunit/A-107",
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
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-1998-0031"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "1998-05-14T09:00:00Z",
        "LA_Source.recordation": "1998-05-14T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-2004-0009",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2004-0009"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2004-03-08T09:00:00Z",
        "LA_Source.recordation": "2004-03-08T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
      "@type": [
        "Feature",
        "LA_SpatialSource"
      ],
      "properties": {
        "LA_Source.sID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialsource/",
          "localId": "S-2010-0012"
        },
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile",
        "LA_Source.availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "LA_Source.acceptance": "2010-09-20T09:00:00Z",
        "LA_Source.recordation": "2010-09-20T09:00:00Z"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-101",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-101"
        },
        "LA_SpatialUnit.label": "A-101",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 450,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-1"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500000,
              5800000
            ],
            [
              500018,
              5800000
            ],
            [
              500018,
              5800025
            ],
            [
              500000,
              5800025
            ],
            [
              500000,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-102",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-102"
        },
        "LA_SpatialUnit.label": "A-102",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 480,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-3"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500018,
              5800000
            ],
            [
              500038,
              5800000
            ],
            [
              500038,
              5800024
            ],
            [
              500018,
              5800024
            ],
            [
              500018,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-103",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-103"
        },
        "LA_SpatialUnit.label": "A-103",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 1200,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500038,
              5800000
            ],
            [
              500078,
              5800000
            ],
            [
              500078,
              5800030
            ],
            [
              500038,
              5800030
            ],
            [
              500038,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-104",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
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
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-105",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-105"
        },
        "LA_SpatialUnit.label": "A-105",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 520,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-7"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500078,
              5800030
            ],
            [
              500104,
              5800030
            ],
            [
              500104,
              5800050
            ],
            [
              500078,
              5800050
            ],
            [
              500078,
              5800030
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-106",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "A-106"
        },
        "LA_SpatialUnit.label": "A-106",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ],
        "LA_SpatialUnit.area": [
          {
            "areaSize": 1100,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9"
        ],
        "VersionedObject.beginLifespanVersion": "1998-05-14T09:00:00Z",
        "VersionedObject.beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031"
      },
      "dct:spatial": {
        "coordinates": [
          [
            [
              500108,
              5800000
            ],
            [
              500152,
              5800000
            ],
            [
              500152,
              5800025
            ],
            [
              500108,
              5800025
            ],
            [
              500108,
              5800000
            ]
          ]
        ],
        "@type": "Polygon"
      }
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-1",
      "@type": [
        "Feature",
        "LA_LegalSpaceBuildingUnit"
      ],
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
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-2",
      "@type": [
        "Feature",
        "LA_LegalSpaceBuildingUnit"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "U-106-2"
        },
        "LA_SpatialUnit.label": "9B",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "LA_SpatialUnit.area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "LA_SpatialUnit.level": "https://id.cadastre.tellaria.example/level/L-106-1",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9B"
        ],
        "LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9B",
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
    },
    {
      "@id": "https://id.cadastre.tellaria.example/spatialunit/U-106-3",
      "@type": [
        "Feature",
        "LA_LegalSpaceBuildingUnit"
      ],
      "properties": {
        "LA_SpatialUnit.suID": {
          "namespace": "https://id.cadastre.tellaria.example/spatialunit/",
          "localId": "U-106-3"
        },
        "LA_SpatialUnit.label": "9C",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual",
        "LA_SpatialUnit.area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "LA_SpatialUnit.dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "LA_SpatialUnit.level": "https://id.cadastre.tellaria.example/level/L-106-2",
        "LA_SpatialUnit.extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9C"
        ],
        "LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9C",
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
    },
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
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-107",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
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
      "@id": "https://id.cadastre.tellaria.example/spatialunit/A-108",
      "@type": [
        "Feature",
        "LA_LegalSpaceParcel"
      ],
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

<https://id.cadastre.tellaria.example/spatialsource/S-2004-0009> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2004-03-08T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2004-03-08T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2004-0009" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> .

<https://id.cadastre.tellaria.example/spatialunit/A-101> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500000 5800000 ) ( 500018 5800000 ) ( 500018 5800025 ) ( 500000 5800025 ) ( 500000 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 450 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-1> ;
    part1:LA_SpatialUnit.label "A-101" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-101" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-102> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500018 5800000 ) ( 500038 5800000 ) ( 500038 5800024 ) ( 500018 5800024 ) ( 500018 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 480 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-3> ;
    part1:LA_SpatialUnit.label "A-102" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-102" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-103> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500038 5800000 ) ( 500078 5800000 ) ( 500078 5800030 ) ( 500038 5800030 ) ( 500038 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 1200 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "A-103" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-103" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other> .

<https://id.cadastre.tellaria.example/spatialunit/A-104> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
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

<https://id.cadastre.tellaria.example/spatialunit/A-105> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500078 5800030 ) ( 500104 5800030 ) ( 500104 5800050 ) ( 500078 5800050 ) ( 500078 5800030 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 520 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-7> ;
    part1:LA_SpatialUnit.label "A-105" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-105" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-106> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500108 5800000 ) ( 500152 5800000 ) ( 500152 5800025 ) ( 500108 5800025 ) ( 500108 5800000 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 1100 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-9> ;
    part1:LA_SpatialUnit.label "A-106" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "A-106" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> ;
    part1:VersionedObject.beginLifespanVersion "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> .

<https://id.cadastre.tellaria.example/spatialunit/A-107> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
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

<https://id.cadastre.tellaria.example/spatialunit/A-108> a geojson:Feature,
        part2:LA_LegalSpaceParcel ;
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

<https://id.cadastre.tellaria.example/spatialunit/U-106-1> a geojson:Feature,
        part2:LA_LegalSpaceBuildingUnit ;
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

<https://id.cadastre.tellaria.example/spatialunit/U-106-2> a geojson:Feature,
        part2:LA_LegalSpaceBuildingUnit ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500110 5800002 ) ( 500120 5800002 ) ( 500120 5.80001e+06 ) ( 500110 5.80001e+06 ) ( 500110 5800002 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 85 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-9B> ;
    part1:LA_SpatialUnit.label "9B" ;
    part1:LA_SpatialUnit.level <https://id.cadastre.tellaria.example/level/L-106-1> ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "U-106-2" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID <https://id.ashford.tellaria.example/building/MC-9B> ;
    part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> .

<https://id.cadastre.tellaria.example/spatialunit/U-106-3> a geojson:Feature,
        part2:LA_LegalSpaceBuildingUnit ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500110 5800002 ) ( 500120 5800002 ) ( 500120 5.80001e+06 ) ( 500110 5.80001e+06 ) ( 500110 5800002 ) ) ) ] ;
    part1:LA_SpatialUnit.area [ part1:LA_AreaValue.areaSize 85 ;
            part1:LA_AreaValue.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea> ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D> ;
    part1:LA_SpatialUnit.extAddressID <https://id.ashford.tellaria.example/address/ML-9C> ;
    part1:LA_SpatialUnit.label "9C" ;
    part1:LA_SpatialUnit.level <https://id.cadastre.tellaria.example/level/L-106-2> ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "U-106-3" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialunit/" ] ;
    part1:VersionedObject.beginEvent <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> ;
    part1:VersionedObject.beginLifespanVersion "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_LegalSpaceBuildingUnit.extPhysicalBuildingUnitID <https://id.ashford.tellaria.example/building/MC-9C> ;
    part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> .

<https://id.cadastre.tellaria.example/spatialsource/S-2010-0012> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2010-09-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2010-0012" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> .

<https://id.cadastre.tellaria.example/spatialsource/S-2027-0007> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "2027-06-20T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-2027-0007" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part1:LA_Source.submission "2027-06-02T09:00:00+00:00"^^xsd:dateTime ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> .

<https://id.cadastre.tellaria.example/spatialsource/S-1998-0031> a geojson:Feature,
        part2:LA_SpatialSource ;
    part1:LA_Source.acceptance "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.availabilityStatus <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable> ;
    part1:LA_Source.recordation "1998-05-14T09:00:00+00:00"^^xsd:dateTime ;
    part1:LA_Source.sID [ part1:Oid.localId "S-1998-0031" ;
            part1:Oid.namespace "https://id.cadastre.tellaria.example/spatialsource/" ] ;
    part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> .

[] a geojson:FeatureCollection ;
    geojson:features <https://id.cadastre.tellaria.example/spatialsource/S-1998-0031>,
        <https://id.cadastre.tellaria.example/spatialsource/S-2004-0009>,
        <https://id.cadastre.tellaria.example/spatialsource/S-2010-0012>,
        <https://id.cadastre.tellaria.example/spatialsource/S-2027-0007>,
        <https://id.cadastre.tellaria.example/spatialunit/A-101>,
        <https://id.cadastre.tellaria.example/spatialunit/A-102>,
        <https://id.cadastre.tellaria.example/spatialunit/A-103>,
        <https://id.cadastre.tellaria.example/spatialunit/A-104>,
        <https://id.cadastre.tellaria.example/spatialunit/A-105>,
        <https://id.cadastre.tellaria.example/spatialunit/A-106>,
        <https://id.cadastre.tellaria.example/spatialunit/A-107>,
        <https://id.cadastre.tellaria.example/spatialunit/A-108>,
        <https://id.cadastre.tellaria.example/spatialunit/U-106-1>,
        <https://id.cadastre.tellaria.example/spatialunit/U-106-2>,
        <https://id.cadastre.tellaria.example/spatialunit/U-106-3> .


```


### Municipality after E5
All objects and versions held by the Municipality at the end of 2027.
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
    },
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
    },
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
      "@id": "https://id.ashford.tellaria.example/zone/HZ-01",
      "@type": [
        "Feature",
        "LA_SpatialUnit"
      ],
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
      "@id": "https://id.ashford.tellaria.example/baunit/HZ-01",
      "@type": [
        "Feature",
        "LA_BAUnit"
      ],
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
      "@id": "https://id.ashford.tellaria.example/restriction/HZ-01",
      "@type": [
        "Feature",
        "LA_Restriction"
      ],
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

<https://id.ashford.tellaria.example/restriction/HZ-01> a geojson:Feature,
        part1:LA_Restriction ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-05> ;
    part1:LA_RRR.rID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/restriction/" ] ;
    part1:LA_RRR.source <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:LA_RRR.unit <https://id.ashford.tellaria.example/baunit/HZ-01> ;
    part1:LA_Restriction.partyRequired true ;
    part1:LA_Restriction.type <https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone> ;
    part1:VersionedObject.beginEvent <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:VersionedObject.beginLifespanVersion "2027-11-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.ashford.tellaria.example/zone/HZ-01> a geojson:Feature,
        part1:LA_SpatialUnit ;
    dct:spatial [ a geojson:Polygon ;
            geojson:coordinates ( ( ( 500076 5799998 ) ( 500154 5799998 ) ( 500154 5800052 ) ( 500076 5800052 ) ( 500076 5799998 ) ) ) ] ;
    part1:LA_SpatialUnit.dimension <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D> ;
    part1:LA_SpatialUnit.label "Mill Lane heritage zone" ;
    part1:LA_SpatialUnit.suID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/zone/" ] ;
    part1:VersionedObject.beginEvent <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
    part1:VersionedObject.beginLifespanVersion "2027-11-01T09:00:00+00:00"^^xsd:dateTime .

<https://id.ashford.tellaria.example/baunit/HZ-01> a geojson:Feature,
        part1:LA_BAUnit ;
    part1:LA_BAUnit.name "Mill Lane heritage zone" ;
    part1:LA_BAUnit.su <https://id.ashford.tellaria.example/zone/HZ-01/v/1> ;
    part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ;
    part1:LA_BAUnit.uID [ part1:Oid.localId "HZ-01" ;
            part1:Oid.namespace "https://id.ashford.tellaria.example/baunit/" ] ;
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
    geojson:features <https://id.ashford.tellaria.example/baunit/HZ-01>,
        <https://id.ashford.tellaria.example/decision/DEC-2027-11>,
        <https://id.ashford.tellaria.example/permit/SUB-2027-03>,
        <https://id.ashford.tellaria.example/restriction/HZ-01>,
        <https://id.ashford.tellaria.example/zone/HZ-01> .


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
  dateOfLastChange: '2027-01-01'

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

