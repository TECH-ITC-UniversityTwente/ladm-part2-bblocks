The UML attribute `geometry` of LA_SpatialUnit is encoded with JSON-FG: `place` carries the geometry in the
CRS named by `coordRefSys`, and `geometry` may carry a WGS 84 copy for GeoJSON clients.

References to other objects are URIs. A reference that serves as legal evidence may point to a specific
version (`{URI}/v/{n}`); otherwise it points to the bare URI, which resolves to the current version.
Code values are concept URIs; labels are looked up from the code list.

### Semantic uplift

The JSON-FG context maps the member name `type` to `@type`. Several LADM classes have an attribute
called `type` as well, so a `jq` step in `semantic-uplift.yaml` renames `type` inside `properties`
before the JSON-LD context is applied: to `areaType` and `volumeType` in area and volume values, and to
`ladmType` everywhere else. Clients that turn this JSON into RDF must run the
same step; it is published with the block.
