-- Generated from the Tellaria scenario of the LADM Part 2 building blocks. Informative example, not part of ISO 19152.

-- E6: Boundary correction of the garden of 7 Mill Lane. One transaction per steward, as each agency records its own part.


-- Cadastre
BEGIN;
INSERT INTO cadastre.object (id, feature_type) VALUES ('https://id.cadastre.tellaria.example/spatialsource/S-2027-0012', 'LA_SpatialSource') ON CONFLICT DO NOTHING;
INSERT INTO cadastre.spatial_source (id, sid_ns, sid_local, source_type, availability_status, submission, acceptance, recordation) VALUES ('https://id.cadastre.tellaria.example/spatialsource/S-2027-0012', 'https://id.cadastre.tellaria.example/spatialsource/', 'S-2027-0012', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_SpatialSourceType#GNSSSurveyFile', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable', '2027-11-22T09:00:00Z'::timestamptz, '2027-12-06T09:00:00Z'::timestamptz, '2027-12-06T09:00:00Z'::timestamptz);
UPDATE cadastre.spatial_unit SET end_lifespan = '2027-12-06T09:00:00Z'::timestamptz, end_event = 'https://id.cadastre.tellaria.example/spatialsource/S-2027-0012'
    WHERE id = 'https://id.cadastre.tellaria.example/spatialunit/A-109' AND version = 1 AND end_lifespan IS NULL;
INSERT INTO cadastre.object (id, feature_type) VALUES ('https://id.cadastre.tellaria.example/spatialunit/A-109', 'LA_LegalSpaceParcel') ON CONFLICT DO NOTHING;
INSERT INTO cadastre.spatial_unit (id, version, feature_type, suid_ns, suid_local, label, use_type, bu_type, area_size, area_type, dimension, surface_relation, ext_address, level, ext_physical_bu, coord_ref_sys, geom, begin_lifespan, end_lifespan, begin_event, end_event, derived_from) VALUES ('https://id.cadastre.tellaria.example/spatialunit/A-109', 2, 'LA_LegalSpaceParcel', 'https://id.cadastre.tellaria.example/spatialunit/', 'A-109', 'A-109', ARRAY['https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_ParcelUseType#residential']::text[], NULL, 315, 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AreaType#officialArea', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_DimensionType#2D', NULL, NULL, NULL, NULL, 'http://www.opengis.net/def/crs/EPSG/0/25832', ST_SetSRID(ST_GeomFromGeoJSON('{"type": "Polygon", "coordinates": [[[500130, 5800030], [500148, 5800030], [500148, 5800047.5], [500130, 5800047.5], [500130, 5800030]]]}'), 25832), '2027-12-06T09:00:00Z'::timestamptz, NULL, 'https://id.cadastre.tellaria.example/spatialsource/S-2027-0012', NULL, NULL);
COMMIT;

-- Registry
BEGIN;
UPDATE registry.baunit SET end_lifespan = '2027-12-08T09:00:00Z'::timestamptz, end_event = 'https://id.cadastre.tellaria.example/spatialsource/S-2027-0012'
    WHERE id = 'https://id.registry.tellaria.example/baunit/B-105' AND version = 1 AND end_lifespan IS NULL;
INSERT INTO registry.object (id, feature_type) VALUES ('https://id.registry.tellaria.example/baunit/B-105', 'LA_BAUnit') ON CONFLICT DO NOTHING;
INSERT INTO registry.baunit (id, version, uid_ns, uid_local, name, baunit_type, su, rrr, sources, begin_lifespan, end_lifespan, begin_event, end_event, derived_from) VALUES ('https://id.registry.tellaria.example/baunit/B-105', 2, 'https://id.registry.tellaria.example/baunit/', 'B-105', '7 Mill Lane', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_BAUnitType#basicAdministrativeUnit', ARRAY['https://id.cadastre.tellaria.example/spatialunit/A-105/v/1', 'https://id.cadastre.tellaria.example/spatialunit/A-109/v/2']::text[], NULL, NULL, '2027-12-08T09:00:00Z'::timestamptz, NULL, 'https://id.cadastre.tellaria.example/spatialsource/S-2027-0012', NULL, NULL);
COMMIT;
