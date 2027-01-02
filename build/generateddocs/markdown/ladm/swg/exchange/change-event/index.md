
# LADM change event (Schema)

`ogc.ladm.swg.exchange.change-event` *v0.1*

A notification that a steward has started or ended versions of LADM objects, as a CloudEvents 1.0 event. Receivers read the new versions from the steward; the event carries no copy of the data.

[*Status*](http://www.opengis.net/def/status): Under development

## Description

A proposal of the SWG, not part of ISO 19152: how a steward tells others that its data changed. The
event follows CloudEvents 1.0. Its subject is the source that records the change; `data` lists the
objects that were created and ended and links to the change set. Receivers do not copy the data: they
read the new versions from the steward.

## Examples

### registry-E1: Transfer of A-101
#### json
```json
{
  "specversion": "1.0",
  "id": "registry-E1",
  "source": "https://id.registry.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-03-15T10:00:00Z",
  "subject": "https://id.registry.tellaria.example/source/D-2027-0101",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E1/registry.json",
    "created": [
      "https://id.registry.tellaria.example/source/D-2027-0101",
      "https://id.registry.tellaria.example/party/P-14/v/1",
      "https://id.registry.tellaria.example/rrr/R-0012/v/1"
    ],
    "ended": [
      "https://id.registry.tellaria.example/rrr/R-0001/v/1"
    ]
  }
}

```


### registry-E2: Mortgage on A-101
#### json
```json
{
  "specversion": "1.0",
  "id": "registry-E2",
  "source": "https://id.registry.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-03-15T10:30:00Z",
  "subject": "https://id.registry.tellaria.example/source/M-2027-0102",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E2/registry.json",
    "created": [
      "https://id.registry.tellaria.example/source/M-2027-0102",
      "https://id.registry.tellaria.example/rrr/R-0013/v/1"
    ],
    "ended": []
  }
}

```


### municipality-E3: Subdivision of A-104
#### json
```json
{
  "specversion": "1.0",
  "id": "municipality-E3",
  "source": "https://id.ashford.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-05-10T09:00:00Z",
  "subject": "https://id.ashford.tellaria.example/permit/SUB-2027-03",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E3/municipality.json",
    "created": [
      "https://id.ashford.tellaria.example/permit/SUB-2027-03"
    ],
    "ended": []
  }
}

```


### cadastre-E3: Subdivision of A-104
#### json
```json
{
  "specversion": "1.0",
  "id": "cadastre-E3",
  "source": "https://id.cadastre.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-06-20T09:00:00Z",
  "subject": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E3/cadastre.json",
    "created": [
      "https://id.cadastre.tellaria.example/spatialsource/S-2027-0007",
      "https://id.cadastre.tellaria.example/spatialunit/A-107/v/1",
      "https://id.cadastre.tellaria.example/spatialunit/A-108/v/1"
    ],
    "ended": [
      "https://id.cadastre.tellaria.example/spatialunit/A-104/v/1"
    ]
  }
}

```


### registry-E3: Subdivision of A-104
#### json
```json
{
  "specversion": "1.0",
  "id": "registry-E3",
  "source": "https://id.registry.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-07-01T09:00:00Z",
  "subject": "https://id.registry.tellaria.example/source/D-2027-0240",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E3/registry.json",
    "created": [
      "https://id.registry.tellaria.example/source/D-2027-0240",
      "https://id.registry.tellaria.example/baunit/B-107/v/1",
      "https://id.registry.tellaria.example/baunit/B-108/v/1",
      "https://id.registry.tellaria.example/rrr/R-0014/v/1",
      "https://id.registry.tellaria.example/rrr/R-0015/v/1",
      "https://id.registry.tellaria.example/rrr/R-0016/v/1"
    ],
    "ended": [
      "https://id.registry.tellaria.example/baunit/B-104/v/1",
      "https://id.registry.tellaria.example/rrr/R-0005/v/1",
      "https://id.registry.tellaria.example/rrr/R-0006/v/1"
    ]
  }
}

```


### registry-E4: Discharge of the Okafor mortgage
#### json
```json
{
  "specversion": "1.0",
  "id": "registry-E4",
  "source": "https://id.registry.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-09-01T09:00:00Z",
  "subject": "https://id.registry.tellaria.example/source/M-2027-0305",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E4/registry.json",
    "created": [
      "https://id.registry.tellaria.example/source/M-2027-0305"
    ],
    "ended": [
      "https://id.registry.tellaria.example/rrr/R-0003/v/1"
    ]
  }
}

```


### municipality-E5: Heritage zone
#### json
```json
{
  "specversion": "1.0",
  "id": "municipality-E5",
  "source": "https://id.ashford.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-11-01T09:00:00Z",
  "subject": "https://id.ashford.tellaria.example/decision/DEC-2027-11",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E5/municipality.json",
    "created": [
      "https://id.ashford.tellaria.example/decision/DEC-2027-11",
      "https://id.ashford.tellaria.example/zone/HZ-01/v/1",
      "https://id.ashford.tellaria.example/baunit/HZ-01/v/1",
      "https://id.ashford.tellaria.example/restriction/HZ-01/v/1"
    ],
    "ended": []
  }
}

```


### cadastre-E6: Boundary correction of the garden of 7 Mill Lane
#### json
```json
{
  "specversion": "1.0",
  "id": "cadastre-E6",
  "source": "https://id.cadastre.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-12-06T09:00:00Z",
  "subject": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E6/cadastre.json",
    "created": [
      "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012",
      "https://id.cadastre.tellaria.example/spatialunit/A-109/v/2"
    ],
    "ended": [
      "https://id.cadastre.tellaria.example/spatialunit/A-109/v/1"
    ]
  }
}

```


### registry-E6: Boundary correction of the garden of 7 Mill Lane
#### json
```json
{
  "specversion": "1.0",
  "id": "registry-E6",
  "source": "https://id.registry.tellaria.example/",
  "type": "org.ogc.ladm.swg.change",
  "time": "2027-12-08T09:00:00Z",
  "subject": "https://id.cadastre.tellaria.example/spatialsource/S-2027-0012",
  "datacontenttype": "application/geo+json",
  "data": {
    "changeSet": "https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/scenario/tellaria/events/E6/registry.json",
    "created": [
      "https://id.registry.tellaria.example/baunit/B-105/v/2"
    ],
    "ended": [
      "https://id.registry.tellaria.example/baunit/B-105/v/1"
    ]
  }
}

```

## Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
title: LADM change event
type: object
required:
- specversion
- id
- source
- type
- time
- subject
- data
properties:
  specversion:
    const: '1.0'
  id:
    type: string
  source:
    type: string
    format: uri
    description: The steward that publishes the change.
  type:
    const: org.ogc.ladm.swg.change
  time:
    type: string
    format: date-time
  subject:
    type: string
    format: uri
    description: The LA_Source that records the change.
  datacontenttype:
    type: string
  data:
    type: object
    required:
    - changeSet
    - created
    - ended
    properties:
      changeSet:
        type: string
        format: uri
        description: Where the change set (a feature collection) can be read.
      created:
        type: array
        items:
          type: string
          format: uri
        description: Version URIs of the versions started, and URIs of new sources.
      ended:
        type: array
        items:
          type: string
          format: uri
        description: Version URIs of the versions ended.
x-bblocks-metadata:
  itemIdentifier: ogc.ladm.swg.exchange.change-event
  register: https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/register.json
  version: '0.1'
  dateOfLastChange: '2027-01-02'

```

Links to the schema:

* YAML version: [schema.yaml](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/exchange/change-event/schema.json)
* JSON version: [schema.json](https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/build/annotated/ladm/swg/exchange/change-event/schema.yaml)

## Sources

* [CloudEvents 1.0 specification](https://github.com/cloudevents/spec)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/exchange/change-event`

