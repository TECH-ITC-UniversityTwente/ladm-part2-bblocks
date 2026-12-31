`groupType` carries the LA_GroupPartyType value. In ISO 19152-1 this attribute is called `type` and
redefines `LA_Party.type`; this encoding keeps `type` for the LA_PartyType value (always *group*) and
uses `groupType` for the kind of group.

### Semantic uplift

The JSON-FG context maps the member name `type` to `@type`. Several LADM classes have an attribute
called `type` as well, so a `jq` step in `semantic-uplift.yaml` renames `type` inside `properties`
before the JSON-LD context is applied: to `areaType` and `volumeType` in area and volume values, and to
`ladmType` everywhere else. Clients that turn this JSON into RDF must run the
same step; it is published with the block.
