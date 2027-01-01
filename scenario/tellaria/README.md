# Tellaria scenario datasets

The shared worked example of the LADM Part 2 building blocks: a fictional town, Ashford, in the fictional
country of Tellaria, where land administration is split over three agencies. The scenario is described in
the SWG working document; the data here is generated from it.

| Folder | Content |
| --- | --- |
| `snapshots/baseline/` | The data of each agency on 1 January 2027 |
| `snapshots/after-E1/` to `after-E5/` | The data of each agency after each event, including versions that have ended |
| `events/E1/` to `events/E5/` | Per event: the change set of each agency involved, and the change events (CloudEvents) they send |

| Event | Date | Agencies |
| --- | --- | --- |
| E1 Transfer of A-101 | 15 March 2027 | Registry |
| E2 Mortgage on A-101 | 15 March 2027 | Registry |
| E3 Subdivision of A-104 | 10 May to 1 July 2027 | Municipality, Cadastre, Registry |
| E4 Discharge of the Okafor mortgage | 1 September 2027 | Registry |
| E5 Heritage zone | 1 November 2027 | Municipality |

Every file is a feature collection that validates against the block `ogc.ladm.swg.profiles.tellaria.feature-collection`.
All identifiers and domains ending in `.example` are fictional.
