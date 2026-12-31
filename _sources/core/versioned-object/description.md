Every LADM class except LA_Source specialises VersionedObject. This block defines its properties for use
inside a feature's `properties` member.

- `beginEvent` and `endEvent` encode the associations *begin* and *end* (role *event*) between
VersionedObject and LA_Source in ISO 19152-1. A version that has ended must name the source that ended it.
- `responsibleParty` encodes the attribute `source` (CI_Responsibility) of VersionedObject. It is renamed
because `source` is also the role name of the associations from RRRs and BAUnits to their sources.
- `derivedFrom` is not part of ISO 19152-1. It records lineage across identifiers, for example from a
parent parcel to the parcels created by a subdivision. A correction that keeps the identifier is a new
version of the same object instead.
