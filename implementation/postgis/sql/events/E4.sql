-- Generated from the Tellaria scenario of the LADM Part 2 building blocks. Informative example, not part of ISO 19152.

-- E4: Discharge of the Okafor mortgage. One transaction per steward, as each agency records its own part.


-- Registry
BEGIN;
INSERT INTO registry.object (id, feature_type) VALUES ('https://id.registry.tellaria.example/source/M-2027-0305', 'LA_AdministrativeSource') ON CONFLICT DO NOTHING;
INSERT INTO registry.admin_source (id, sid_ns, sid_local, source_type, availability_status, submission, acceptance, recordation, maintype, conveyancer) VALUES ('https://id.registry.tellaria.example/source/M-2027-0305', 'https://id.registry.tellaria.example/source/', 'M-2027-0305', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable', NULL, '2027-09-01T09:00:00Z'::timestamptz, '2027-09-01T09:00:00Z'::timestamptz, 'documentDigital', ARRAY['https://id.registry.tellaria.example/party/P-12']::text[]);
UPDATE registry.rrr SET end_lifespan = '2027-09-01T09:00:00Z'::timestamptz, end_event = 'https://id.registry.tellaria.example/source/M-2027-0305'
    WHERE id = 'https://id.registry.tellaria.example/rrr/R-0003' AND version = 1 AND end_lifespan IS NULL;
COMMIT;
