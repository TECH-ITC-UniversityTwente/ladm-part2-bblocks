
# Tellaria feature collection (Schema)

`ogc.ladm.swg.profiles.tellaria.feature-collection` *v0.1*

A collection of Tellaria objects: what one agency publishes, or the change set it sends after an event. Includes the rule that current ownership shares of a BAUnit add up to 1.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

The scenario datasets of Tellaria: the Registry and the Cadastre at baseline, the change set of each
agency for each event in 2027, and each agency's data at the end of 2027. Every feature must conform to
the Tellaria profile of its class.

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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T11:00:00Z",
        "recordation": "2004-03-08T11:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2012-02-06T09:00:00Z",
        "recordation": "2012-02-06T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2015-04-02T10:00:00Z",
        "recordation": "2015-04-02T10:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:00:00Z",
        "recordation": "2018-06-12T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:30:00Z",
        "recordation": "2018-06-12T09:30:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2021-10-11T09:00:00Z",
        "recordation": "2021-10-11T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "a2m8xd"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_Party.name": "Ben Okafor",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "q9w4ne"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_Party.name": "Clara Okafor",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "groupID": {
          "namespace": "https://id.registry.tellaria.example/group/",
          "localId": "G-01"
        },
        "groupType": "https://defs.tellaria.example/codelist/LA_GroupPartyType/maritalCommunity",
        "parties": [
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
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_Party.name": "Okafor couple",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group"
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
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
        "LA_Party.name": "Northbank Ltd",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-0001"
          }
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_Party.name": "Ashford Municipality",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-7730"
          }
        ],
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310",
        "LA_Party.name": "Harbor Developments Ltd",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "z5c1rt"
          }
        ],
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420",
        "LA_Party.name": "Lena Novak",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-5120"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560",
        "LA_Party.name": "Mill Court Owners' Association",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "m0p7hs"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561",
        "LA_Party.name": "Farah Moreau",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "t3k6va"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562",
        "LA_Party.name": "Gustav Tan",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "i8r2gb"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563",
        "LA_Party.name": "Ines Iversen",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_Party.name": "Daniel Lindqvist",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_Party.name": "Esra Haddad",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "beginLifespanVersion": "2004-03-08T11:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
        "LA_Party.name": "Owner of B-105",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit",
        "LA_Party.unit": [
          "https://id.registry.tellaria.example/baunit/B-105"
        ]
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-101/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "1 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-102/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "3 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-103/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "Mill Lane park",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "Mill Lane, lot A-104",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "7 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-106/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560",
        "LA_BAUnit.name": "Mill Court, parcel and common parts",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561",
        "LA_BAUnit.name": "Mill Court 9A",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562",
        "LA_BAUnit.name": "Mill Court 9B",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563",
        "LA_BAUnit.name": "Mill Court 9C",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-01",
        "beginLifespanVersion": "2015-04-02T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2015-0101"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/G-01",
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2018-0233"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102"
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
        "beginLifespanVersion": "2018-06-12T09:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/M-2018-0234"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-05",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-1998-0007"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-103"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2021-0310"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104"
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
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "beginLifespanVersion": "2004-03-08T11:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2004-0118"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-07",
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2012-0420"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-105"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-09",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0561"
        ],
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-1"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-10",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0562"
        ],
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-2"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-11",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0563"
        ],
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-3"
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
        "party": "https://id.registry.tellaria.example/party/P-08",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0560"
        ],
        "LA_Responsibility.type": "https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ],
        [ part1:LA_BAUnit.name "1 Mill Lane" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "3 Mill Lane" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "7 Mill Lane" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Court 9A" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Court 9B" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Court 9C" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Court, parcel and common parts" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane park" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane, lot A-104" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_Party.name "Anna Berg" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Ashford Municipality" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_Party.name "Ben Okafor" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Clara Okafor" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Daniel Lindqvist" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Esra Haddad" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Farah Moreau" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Gustav Tan" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Harbor Developments Ltd" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_Party.name "Ines Iversen" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_Party.name "Lena Novak" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Mill Court Owners' Association" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_Party.name "Northbank Ltd" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_Party.name "Okafor couple" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group> ],
        [ part1:LA_Party.name "Owner of B-105" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit> ;
            part1:LA_Party.unit <https://id.registry.tellaria.example/baunit/B-105> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-1998-0007> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-103> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2004-0118> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0560> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106> ;
            part1:LA_Responsibility.type <https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0561> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-1> ;
            part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0562> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-2> ;
            part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0563> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-3> ;
            part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2012-0420> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-105> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2015-0101> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2018-0233> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2021-0310> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2018-0234> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T09:00:00Z",
        "recordation": "2004-03-08T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile"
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
        "area": [
          {
            "areaSize": 450,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 480,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-3"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 1200,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other"
        ]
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
        "area": [
          {
            "areaSize": 900,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ]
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
        "area": [
          {
            "areaSize": 520,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-7"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 1100,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-0",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9A"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9A",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual"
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
        "area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-1",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9B"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9B",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual"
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
        "area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-2",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9C"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9C",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .

[] geojson:features [ part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> ],
        [ part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> ],
        [ part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-03-15T10:00:00Z",
        "recordation": "2027-03-15T10:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "r7j2ku"
          }
        ],
        "beginLifespanVersion": "2027-03-15T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101",
        "LA_Party.name": "Malik Rahman",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-01",
        "beginLifespanVersion": "2015-04-02T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101",
        "endLifespanVersion": "2027-03-15T10:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2015-0101"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-14",
        "beginLifespanVersion": "2027-03-15T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0101"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_Party.name "Malik Rahman" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2015-0101> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0101> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-03-15T10:30:00Z",
        "recordation": "2027-03-15T10:30:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage"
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
        "beginLifespanVersion": "2027-03-15T10:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2027-0102",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/M-2027-0102"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2027-0102> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-05-10T09:00:00Z",
        "recordation": "2027-05-10T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ],
        "LA_AdministrativeSource.type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/subdivisionPermit"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ part1:LA_AdministrativeSource.type <https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/subdivisionPermit> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-06-20T09:00:00Z",
        "recordation": "2027-06-20T09:00:00Z",
        "submission": "2027-06-02T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile"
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
        "area": [
          {
            "areaSize": 900,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "endLifespanVersion": "2027-06-20T09:00:00Z",
        "endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ]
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
        "area": [
          {
            "areaSize": 600,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-06-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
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
        "area": [
          {
            "areaSize": 300,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-06-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ]
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .

[] geojson:features [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-07-01T09:00:00Z",
        "recordation": "2027-07-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "LA_BAUnit.name": "Mill Lane, lot A-104",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2021-0310"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104"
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
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "beginLifespanVersion": "2004-03-08T11:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2004-0118"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-107/v/1"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ],
        "LA_BAUnit.name": "Mill Lane, lot A-107",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-108/v/1"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ],
        "LA_BAUnit.name": "Mill Lane, lot A-108",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ],
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-107"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ],
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-108"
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
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0006"
        ],
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-108"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_BAUnit.name "Mill Lane, lot A-104" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane, lot A-107" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane, lot A-108" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2004-0118> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2021-0310> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-107> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-108> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-108> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-09-01T09:00:00Z",
        "recordation": "2027-09-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage"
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
        "beginLifespanVersion": "2018-06-12T09:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
        "endLifespanVersion": "2027-09-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/M-2027-0305",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/M-2018-0234"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2018-0234> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-11-01T09:00:00Z",
        "recordation": "2027-11-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ],
        "LA_AdministrativeSource.type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/municipalDecision"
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
        "su": [
          "https://id.ashford.tellaria.example/zone/HZ-01/v/1"
        ],
        "beginLifespanVersion": "2027-11-01T09:00:00Z",
        "beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11",
        "LA_BAUnit.name": "Mill Lane heritage zone",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-05",
        "beginLifespanVersion": "2027-11-01T09:00:00Z",
        "beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11",
        "LA_RRR.source": [
          "https://id.ashford.tellaria.example/decision/DEC-2027-11"
        ],
        "LA_Restriction.type": "https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone",
        "LA_RRR.unit": "https://id.ashford.tellaria.example/baunit/HZ-01"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ ],
        [ part1:LA_AdministrativeSource.type <https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/municipalDecision> ],
        [ part1:LA_BAUnit.name "Mill Lane heritage zone" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_RRR.source <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
            part1:LA_RRR.unit <https://id.ashford.tellaria.example/baunit/HZ-01> ;
            part1:LA_Restriction.type <https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T11:00:00Z",
        "recordation": "2004-03-08T11:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2012-02-06T09:00:00Z",
        "recordation": "2012-02-06T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2015-04-02T10:00:00Z",
        "recordation": "2015-04-02T10:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:00:00Z",
        "recordation": "2018-06-12T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2018-06-12T09:30:00Z",
        "recordation": "2018-06-12T09:30:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2021-10-11T09:00:00Z",
        "recordation": "2021-10-11T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "a2m8xd"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_Party.name": "Ben Okafor",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "q9w4ne"
          }
        ],
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_Party.name": "Clara Okafor",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "groupID": {
          "namespace": "https://id.registry.tellaria.example/group/",
          "localId": "G-01"
        },
        "groupType": "https://defs.tellaria.example/codelist/LA_GroupPartyType/maritalCommunity",
        "parties": [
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
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_Party.name": "Okafor couple",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group"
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
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
        "LA_Party.name": "Northbank Ltd",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-0001"
          }
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_Party.name": "Ashford Municipality",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-7730"
          }
        ],
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310",
        "LA_Party.name": "Harbor Developments Ltd",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "z5c1rt"
          }
        ],
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420",
        "LA_Party.name": "Lena Novak",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "org-5120"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560",
        "LA_Party.name": "Mill Court Owners' Association",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "m0p7hs"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561",
        "LA_Party.name": "Farah Moreau",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "t3k6va"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562",
        "LA_Party.name": "Gustav Tan",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "i8r2gb"
          }
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563",
        "LA_Party.name": "Ines Iversen",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_Party.name": "Daniel Lindqvist",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_Party.name": "Esra Haddad",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "beginLifespanVersion": "2004-03-08T11:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
        "LA_Party.name": "Owner of B-105",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit",
        "LA_Party.unit": [
          "https://id.registry.tellaria.example/baunit/B-105"
        ]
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-101/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "1 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-102/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "3 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-103/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "Mill Lane park",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "LA_BAUnit.name": "Mill Lane, lot A-104",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-105/v/1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_BAUnit.name": "7 Mill Lane",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-106/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560",
        "LA_BAUnit.name": "Mill Court, parcel and common parts",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-1/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561",
        "LA_BAUnit.name": "Mill Court 9A",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-2/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562",
        "LA_BAUnit.name": "Mill Court 9B",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/U-106-3/v/1"
        ],
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563",
        "LA_BAUnit.name": "Mill Court 9C",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-01",
        "beginLifespanVersion": "2015-04-02T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2015-0101",
        "endLifespanVersion": "2027-03-15T10:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2015-0101"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/G-01",
        "beginLifespanVersion": "2018-06-12T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2018-0233",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2018-0233"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102"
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
        "beginLifespanVersion": "2018-06-12T09:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2018-0234",
        "endLifespanVersion": "2027-09-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/M-2027-0305",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/M-2018-0234"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-102"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-05",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-1998-0007",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-1998-0007"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-103"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "beginLifespanVersion": "2021-10-11T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2021-0310",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2021-0310"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104"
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
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "beginLifespanVersion": "2004-03-08T11:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2004-0118",
        "endLifespanVersion": "2027-07-01T09:00:00Z",
        "endEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2004-0118"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-104"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-07",
        "beginLifespanVersion": "2012-02-06T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2012-0420",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2012-0420"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-105"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-09",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0561",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0561"
        ],
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-1"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-10",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0562",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0562"
        ],
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-2"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-11",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0563",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0563"
        ],
        "LA_Right.type": "https://defs.tellaria.example/codelist/LA_RightType/apartmentRight",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106-3"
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
        "party": "https://id.registry.tellaria.example/party/P-08",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2010-0560",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2010-0560"
        ],
        "LA_Responsibility.type": "https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-106"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-03-15T10:00:00Z",
        "recordation": "2027-03-15T10:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "extPID": [
          {
            "namespace": "https://id.persons.tellaria.example/",
            "localId": "r7j2ku"
          }
        ],
        "beginLifespanVersion": "2027-03-15T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101",
        "LA_Party.name": "Malik Rahman",
        "LA_Party.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-14",
        "beginLifespanVersion": "2027-03-15T10:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0101",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0101"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-03-15T10:30:00Z",
        "recordation": "2027-03-15T10:30:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage"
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
        "beginLifespanVersion": "2027-03-15T10:30:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/M-2027-0102",
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/M-2027-0102"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-101"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-07-01T09:00:00Z",
        "recordation": "2027-07-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-107/v/1"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ],
        "LA_BAUnit.name": "Mill Lane, lot A-107",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "su": [
          "https://id.cadastre.tellaria.example/spatialunit/A-108/v/1"
        ],
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/baunit/B-104"
        ],
        "LA_BAUnit.name": "Mill Lane, lot A-108",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ],
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-107"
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
        "share": {
          "numerator": 1,
          "denominator": 1
        },
        "shareCheck": true,
        "party": "https://id.registry.tellaria.example/party/P-06",
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0005"
        ],
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "LA_Right.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-108"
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
        "description": "Right of way along the footpath to A-105",
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-15",
        "beginLifespanVersion": "2027-07-01T09:00:00Z",
        "beginEvent": "https://id.registry.tellaria.example/source/D-2027-0240",
        "derivedFrom": [
          "https://id.registry.tellaria.example/rrr/R-0006"
        ],
        "LA_RRR.source": [
          "https://id.registry.tellaria.example/source/D-2027-0240"
        ],
        "LA_Restriction.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude",
        "LA_RRR.unit": "https://id.registry.tellaria.example/baunit/B-108"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-09-01T09:00:00Z",
        "recordation": "2027-09-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-12"
        ],
        "LA_AdministrativeSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage> ],
        [ part1:LA_BAUnit.name "1 Mill Lane" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "3 Mill Lane" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "7 Mill Lane" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Court 9A" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Court 9B" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_BAUnit.name "Mill Court 9C" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Court, parcel and common parts" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane park" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane, lot A-104" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane, lot A-107" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_BAUnit.name "Mill Lane, lot A-108" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_Party.name "Anna Berg" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Ashford Municipality" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_Party.name "Ben Okafor" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Clara Okafor" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_Party.name "Daniel Lindqvist" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Esra Haddad" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Farah Moreau" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Gustav Tan" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Harbor Developments Ltd" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_Party.name "Ines Iversen" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Lena Novak" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Malik Rahman" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson> ],
        [ part1:LA_Party.name "Mill Court Owners' Association" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_Party.name "Northbank Ltd" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#nonNaturalPerson> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_Party.name "Okafor couple" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#group> ],
        [ part1:LA_Party.name "Owner of B-105" ;
            part1:LA_Party.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#baunit> ;
            part1:LA_Party.unit <https://id.registry.tellaria.example/baunit/B-105> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-1998-0007> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-103> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2004-0118> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0560> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106> ;
            part1:LA_Responsibility.type <https://defs.tellaria.example/codelist/LA_ResponsibilityType/commonPartsMaintenance> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0561> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-1> ;
            part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0562> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-2> ;
            part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2010-0563> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-106-3> ;
            part1:LA_Right.type <https://defs.tellaria.example/codelist/LA_RightType/apartmentRight> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2012-0420> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-105> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2015-0101> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2018-0233> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2021-0310> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-104> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0101> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-107> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-108> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#servitude> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2027-0240> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-108> ;
            part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2018-0234> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ],
        [ part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2027-0102> ;
            part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-101> ;
            part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ],
        [ part1:LA_AdministrativeSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "1998-05-14T09:00:00Z",
        "recordation": "1998-05-14T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2004-03-08T09:00:00Z",
        "recordation": "2004-03-08T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2010-09-20T09:00:00Z",
        "recordation": "2010-09-20T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile"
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
        "area": [
          {
            "areaSize": 450,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-1"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 480,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-3"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 1200,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other"
        ]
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
        "area": [
          {
            "areaSize": 900,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "endLifespanVersion": "2027-06-20T09:00:00Z",
        "endEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ]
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
        "area": [
          {
            "areaSize": 520,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-7"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 1100,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9"
        ],
        "beginLifespanVersion": "1998-05-14T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-1998-0031",
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential"
        ]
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
        "area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-0",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9A"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9A",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual"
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
        "area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-1",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9B"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9B",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual"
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
        "area": [
          {
            "areaSize": 85,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#surveyedArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#3D",
        "level": "https://id.cadastre.tellaria.example/level/L-106-2",
        "extAddressID": [
          "https://id.ashford.tellaria.example/address/ML-9C"
        ],
        "extPhysicalBuildingUnitID": "https://id.ashford.tellaria.example/building/MC-9C",
        "beginLifespanVersion": "2010-09-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2010-0012",
        "LA_LegalSpaceBuildingUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-06-20T09:00:00Z",
        "recordation": "2027-06-20T09:00:00Z",
        "submission": "2027-06-02T09:00:00Z",
        "LA_SpatialSource.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile"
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
        "area": [
          {
            "areaSize": 600,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-06-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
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
        "area": [
          {
            "areaSize": 300,
            "areaType": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea"
          }
        ],
        "dimension": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D",
        "beginLifespanVersion": "2027-06-20T09:00:00Z",
        "beginEvent": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
        "derivedFrom": [
          "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
        ],
        "LA_LegalSpaceParcel.type": [
          "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant"
        ]
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .

[] geojson:features [ part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> ],
        [ part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> ],
        [ part2:LA_SpatialSource.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#analogueMap> ],
        [ part2:LA_LegalSpaceBuildingUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BuildingUnitType#individual> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#other> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> ],
        [ part2:LA_LegalSpaceParcel.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#vacant> ] .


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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-05-10T09:00:00Z",
        "recordation": "2027-05-10T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ],
        "LA_AdministrativeSource.type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/subdivisionPermit"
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
        "availabilityStatus": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable",
        "acceptance": "2027-11-01T09:00:00Z",
        "recordation": "2027-11-01T09:00:00Z",
        "maintype": "documentDigital",
        "conveyancer": [
          "https://id.registry.tellaria.example/party/P-05"
        ],
        "LA_AdministrativeSource.type": "https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/municipalDecision"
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
        "su": [
          "https://id.ashford.tellaria.example/zone/HZ-01/v/1"
        ],
        "beginLifespanVersion": "2027-11-01T09:00:00Z",
        "beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11",
        "LA_BAUnit.name": "Mill Lane heritage zone",
        "LA_BAUnit.type": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit"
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
        "partyRequired": true,
        "party": "https://id.registry.tellaria.example/party/P-05",
        "beginLifespanVersion": "2027-11-01T09:00:00Z",
        "beginEvent": "https://id.ashford.tellaria.example/decision/DEC-2027-11",
        "LA_RRR.source": [
          "https://id.ashford.tellaria.example/decision/DEC-2027-11"
        ],
        "LA_Restriction.type": "https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone",
        "LA_RRR.unit": "https://id.ashford.tellaria.example/baunit/HZ-01"
      }
    }
  ]
}
```

#### ttl
```ttl
@prefix geojson: <https://purl.org/geojson/vocab#> .
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .

[] geojson:features [ ],
        [ part1:LA_AdministrativeSource.type <https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/municipalDecision> ],
        [ part1:LA_AdministrativeSource.type <https://defs.tellaria.example/codelist/LA_AdministrativeSourceType/subdivisionPermit> ],
        [ part1:LA_BAUnit.name "Mill Lane heritage zone" ;
            part1:LA_BAUnit.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit> ],
        [ part1:LA_RRR.source <https://id.ashford.tellaria.example/decision/DEC-2027-11> ;
            part1:LA_RRR.unit <https://id.ashford.tellaria.example/baunit/HZ-01> ;
            part1:LA_Restriction.type <https://defs.tellaria.example/codelist/LA_RestrictionType/heritageZone> ] .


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
    "LA_Party.type": {
      "@id": "part1:LA_Party.type",
      "@type": "@id"
    },
    "LA_Party.name": "part1:LA_Party.name",
    "LA_Party.unit": {
      "@id": "part1:LA_Party.unit",
      "@type": "@id"
    },
    "VersionedObject.quality": "part1:VersionedObject.quality",
    "VersionedObject": "part1:VersionedObject",
    "LA_GroupParty": "part1:LA_GroupParty",
    "numerator": "part1:Fraction.numerator",
    "denominator": "part1:Fraction.denominator",
    "LA_PartyMember.party": {
      "@id": "part1:LA_PartyMember.party",
      "@type": "@id"
    },
    "LA_PartyMember.share": "part1:LA_PartyMember.share",
    "LA_BAUnit": "part1:LA_BAUnit",
    "LA_BAUnit.type": {
      "@id": "part1:LA_BAUnit.type",
      "@type": "@id"
    },
    "LA_BAUnit.name": "part1:LA_BAUnit.name",
    "LA_BAUnit.source": {
      "@id": "part1:LA_BAUnit.source",
      "@type": "@id"
    },
    "LA_RRR": "part1:LA_RRR",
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
    "LA_Mortgage": "part2:LA_Mortgage",
    "value": "rdf:value",
    "currency": "schema:currency",
    "LA_Responsibility": "part1:LA_Responsibility",
    "LA_Responsibility.type": {
      "@id": "part1:LA_Responsibility.type",
      "@type": "@id"
    },
    "LA_Source": "part1:LA_Source",
    "LA_Source.quality": "part1:LA_Source.quality",
    "LA_Source.source": "part1:LA_Source.source",
    "LA_AdministrativeSource": "part1:LA_AdministrativeSource",
    "LA_AdministrativeSource.type": {
      "@id": "part1:LA_AdministrativeSource.type",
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

