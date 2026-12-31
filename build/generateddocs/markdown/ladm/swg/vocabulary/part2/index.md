
# LADM Part 2 terms (provisional) (Model)

`ogc.ladm.swg.vocabulary.part2` *v0.1*

OWL classes and properties for the ISO 19152-2:2025 terms used by the land registration blocks, with SHACL shapes that check code values. Provisional terms of the OGC LADM SWG, published in this register until the DWG and SWG decide on a permanent namespace. Definitions come from the UML model of ISO 19152-1 and ISO 19152-2.

[*Status*](http://www.opengis.net/def/status): Under development

## Examples

### Mortgage on B-102 (R-0003) in RDF
#### turtle
```turtle
@prefix part1: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part1#> .
@prefix part2: <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/part2#> .

<https://id.registry.tellaria.example/rrr/R-0003> a part2:LA_Mortgage ;
    part1:LA_Restriction.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage> ;
    part2:LA_Mortgage.type <https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#levelPayment> ;
    part2:LA_Mortgage.ranking 1 ;
    part2:LA_Mortgage.right <https://id.registry.tellaria.example/rrr/R-0002> ;
    part1:LA_RRR.party <https://id.registry.tellaria.example/party/P-04> ;
    part1:LA_RRR.unit <https://id.registry.tellaria.example/baunit/B-102> ;
    part1:LA_RRR.source <https://id.registry.tellaria.example/source/M-2018-0234> ;
    part1:VersionedObject.beginEvent <https://id.registry.tellaria.example/source/M-2018-0234> .

```

## Sources

* [ISO 19152-2:2025](https://www.iso.org/standard/81264.html)
* [ISO/TC 211 harmonised UML model (EA export of the LADM classes)](https://github.com/ISO-TC211/HMMG)

# For developers

The source code for this Building Block can be found in the following repository:

* URL: [https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks](https://github.com/TECH-ITC-UniversityTwente/ladm-part2-bblocks)
* Path: `_sources/vocabulary/part2`

