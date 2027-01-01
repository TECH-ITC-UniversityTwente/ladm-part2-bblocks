A JSON-FG style feature collection whose features are LADM objects of any class. A steward uses it to
publish its data, and to send a **change set**: the versions that one event started or ended. A version
that ended carries `endLifespanVersion` and `endEvent`; a new object or version carries `beginEvent`.

### Semantic uplift

The JSON-FG context maps the member name `type` to `@type`. Several LADM classes have an attribute
called `type`, and some names (`type`, `source`, `name`, `unit`, `quality`, and `party` and `share` of
group members) mean different things in different classes. A `jq` step in `semantic-uplift.yaml`
therefore qualifies these names by their UML owner class inside `properties` (for example `type` of an
LA_Right becomes `LA_Right.type`) before the JSON-LD context is applied. This lets one context serve
collections that mix parties, BAUnits, RRRs and sources. Area and volume values use `areaType` and
`volumeType`. Clients that turn this JSON into RDF must run the
same step; it is published with the block.
