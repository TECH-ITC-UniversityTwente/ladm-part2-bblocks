
# LADM Part 1 terms (provisional) (Model)

`ogc.ladm.swg.vocabulary.part1` *v0.1*

OWL classes and properties for the ISO 19152-1:2024 terms used by the land registration blocks, with SHACL shapes that check code values and the shares of group party members. Provisional terms of the OGC LADM SWG, published in this register until the DWG and SWG decide on a permanent namespace. Definitions come from the UML model of ISO 19152-1 and ISO 19152-2.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### Ownership of B-102 (R-0002) in RDF
The right R-0002 of the Tellaria scenario, using the provisional Part 1 terms.
#### turtle
```turtle
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://id.registry.tellaria.example/rrr/R-0002> a part1:LA_Right ;
    part1:LA_Right.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/G-01> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/D-2018-0233> ;
    part1:VersionedObject.beginLifespanVersion "2018-06-12T09:00:00Z"^^xsd:dateTime ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/D-2018-0233> .

```

## Sources

* [ISO 19152-1:2024](https://www.iso.org/standard/81263.html)
* [ISO/TC 211 harmonised UML model (EA export of the LADM classes)](https://github.com/ISO-TC211/HMMG)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/vocabulary/part1`

