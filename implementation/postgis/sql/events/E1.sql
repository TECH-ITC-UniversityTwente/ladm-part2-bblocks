-- Generated from the Tellaria scenario of the LADM Part 2 building blocks. Informative example, not part of ISO 19152.

-- E1: Transfer of A-101. One transaction per steward, as each agency records its own part.


-- Registry
BEGIN;
INSERT INTO registry.object (id, feature_type) VALUES ('https://id.registry.tellaria.example/source/D-2027-0101', 'LA_AdministrativeSource') ON CONFLICT DO NOTHING;
INSERT INTO registry.admin_source (id, sid_ns, sid_local, source_type, availability_status, submission, acceptance, recordation, maintype, conveyancer) VALUES ('https://id.registry.tellaria.example/source/D-2027-0101', 'https://id.registry.tellaria.example/source/', 'D-2027-0101', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#deed', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable', NULL, '2027-03-15T10:00:00Z'::timestamptz, '2027-03-15T10:00:00Z'::timestamptz, 'documentDigital', ARRAY['https://id.registry.tellaria.example/party/P-12']::text[]);
INSERT INTO registry.object (id, feature_type) VALUES ('https://id.registry.tellaria.example/party/P-14', 'LA_Party') ON CONFLICT DO NOTHING;
INSERT INTO registry.party (id, version, pid_ns, pid_local, party_type, name, ext_pid, roles, units, begin_lifespan, end_lifespan, begin_event, end_event, derived_from) VALUES ('https://id.registry.tellaria.example/party/P-14', 1, 'https://id.registry.tellaria.example/party/', 'P-14', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_PartyType#naturalPerson', 'Malik Rahman', '[{"namespace": "https://id.persons.tellaria.example/", "localId": "r7j2ku"}]'::jsonb, NULL, NULL, '2027-03-15T10:00:00Z'::timestamptz, NULL, 'https://id.registry.tellaria.example/source/D-2027-0101', NULL, NULL);
UPDATE registry.rrr SET end_lifespan = '2027-03-15T10:00:00Z'::timestamptz, end_event = 'https://id.registry.tellaria.example/source/D-2027-0101'
    WHERE id = 'https://id.registry.tellaria.example/rrr/R-0001' AND version = 1 AND end_lifespan IS NULL;
INSERT INTO registry.object (id, feature_type) VALUES ('https://id.registry.tellaria.example/rrr/R-0012', 'LA_Right') ON CONFLICT DO NOTHING;
INSERT INTO registry.rrr (id, version, feature_type, rid_ns, rid_local, rrr_type, description, share_num, share_den, share_check, party, unit, sources, party_required, amount_value, amount_currency, interest_rate, ranking, mortgage_type, encumbered_rights, begin_lifespan, end_lifespan, begin_event, end_event, derived_from) VALUES ('https://id.registry.tellaria.example/rrr/R-0012', 1, 'LA_Right', 'https://id.registry.tellaria.example/rrr/', 'R-0012', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RightType#ownership', NULL, 1, 1, TRUE, 'https://id.registry.tellaria.example/party/P-14', 'https://id.registry.tellaria.example/baunit/B-101', ARRAY['https://id.registry.tellaria.example/source/D-2027-0101']::text[], NULL, NULL, NULL, NULL, NULL, NULL, NULL, '2027-03-15T10:00:00Z'::timestamptz, NULL, 'https://id.registry.tellaria.example/source/D-2027-0101', NULL, NULL);
COMMIT;
