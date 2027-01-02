# Tellaria scenario datasets

The shared worked example of the LADM Part 2 building blocks: a fictional town, Ashford, in the fictional
country of Tellaria, where land administration is split over three agencies. The scenario is described in
the SWG working document; the data here is generated from it.

| Folder | Content |
| --- | --- |
| `snapshots/baseline/` | The data of each agency on 1 January 2027 |
| `snapshots/after-E1/` to `after-E6/` | The data of each agency after each event, including versions that have ended |
| `events/E1/` to `events/E6/` | Per event: the change set of each agency involved, and the change events (CloudEvents) they send |

| Event | Date | Agencies |
| --- | --- | --- |
| E1 Transfer of A-101 | 15 March 2027 | Registry |
| E2 Mortgage on A-101 | 15 March 2027 | Registry |
| E3 Subdivision of A-104 | 10 May to 1 July 2027 | Municipality, Cadastre, Registry |
| E4 Discharge of the Okafor mortgage | 1 September 2027 | Registry |
| E5 Heritage zone | 1 November 2027 | Municipality |
| E6 Boundary correction of the garden of 7 Mill Lane | 6 to 8 December 2027 | Cadastre, Registry |

Every file is a feature collection that validates against the block `ogc.ladm.swg.profiles.tellaria.feature-collection`;
the snapshots are complete datasets and also validate against `ogc.ladm.swg.profiles.tellaria.dataset`, which adds
the rule that every current BAUnit has at least one current RRR.

Every version of an object has the object's URI as `id` and its own version URI as `versionId` (`{id}/v/{n}`). A
snapshot holds every version an agency has published: after E6 it has versions 1 and 2 of the garden parcel A-109
(Cadastre) and of the BAUnit B-105, 7 Mill Lane, which has two spatial units, the house parcel A-105 and the
garden A-109 (Registry).
All identifiers and domains ending in `.example` are fictional.
