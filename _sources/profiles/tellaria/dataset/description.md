A complete dataset of one Tellaria agency: every object it holds, with its ended versions. It is a Tellaria
feature collection with one more rule, checked on the whole dataset:

- **Every current BAUnit has at least one current RRR.** In ISO 19152-1 a BAUnit has 1..* RRRs (association
  unitRrr), but the encoding writes this association at the RRR end only: each RRR names its BAUnit in `unit`.
  The multiplicity therefore cannot be checked on a BAUnit feature. It is a rule on the dataset, and a change set
  need not satisfy it (the E6 change set of the Registry holds a new version of B-105 without its RRR).

In Tellaria every agency's RRRs name only that agency's BAUnits, so each agency can check the rule on its own
data. Where RRRs of one BAUnit were held by several agencies, the check would need all of their data.

### Semantic uplift

Before the JSON-LD context is applied, a `jq` step in `semantic-uplift.yaml` replaces every LADM property
name inside `properties` by its name qualified with the UML owner class (for example `share` of an LA_Right
becomes `LA_RRR.share`, `type` becomes `LA_Right.type`), and turns `id`, `type` and `featureType` into
`@id` and `@type`. The JSON keeps the ISO 19152 names; only the RDF conversion sees the qualified ones.
This avoids two problems: JSON-FG maps `type` to `@type`, which clashes with the LADM attributes called
`type`; and names such as `source` or `unit` mean different things in different classes, which would
break one context for collections of mixed classes. Clients that turn this JSON into RDF must run the
same step; it is published with the block. Area and volume values use `areaType` and `volumeType`.
