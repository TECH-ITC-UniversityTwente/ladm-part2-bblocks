-- Generated from the Tellaria scenario of the LADM Part 2 building blocks. Informative example, not part of ISO 19152.

-- E2: Mortgage on A-101. One transaction per steward, as each agency records its own part.


-- Registry
BEGIN;
INSERT INTO registry.object (id, feature_type) VALUES ('https://id.registry.tellaria.example/source/M-2027-0102', 'LA_AdministrativeSource') ON CONFLICT DO NOTHING;
INSERT INTO registry.admin_source (id, sid_ns, sid_local, source_type, availability_status, submission, acceptance, recordation, maintype, conveyancer) VALUES ('https://id.registry.tellaria.example/source/M-2027-0102', 'https://id.registry.tellaria.example/source/', 'M-2027-0102', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AdministrativeSourceType#mortgage', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_AvailabilityStatusType#documentAvailable', NULL, '2027-03-15T10:30:00Z'::timestamptz, '2027-03-15T10:30:00Z'::timestamptz, 'documentDigital', ARRAY['https://id.registry.tellaria.example/party/P-12']::text[]);
INSERT INTO registry.object (id, feature_type) VALUES ('https://id.registry.tellaria.example/rrr/R-0013', 'LA_Mortgage') ON CONFLICT DO NOTHING;
INSERT INTO registry.rrr (id, version, feature_type, rid_ns, rid_local, rrr_type, description, share_num, share_den, share_check, party, unit, sources, party_required, amount_value, amount_currency, interest_rate, ranking, mortgage_type, encumbered_rights, begin_lifespan, end_lifespan, begin_event, end_event, derived_from) VALUES ('https://id.registry.tellaria.example/rrr/R-0013', 1, 'LA_Mortgage', 'https://id.registry.tellaria.example/rrr/', 'R-0013', 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_RestrictionType#mortgage', NULL, NULL, NULL, NULL, 'https://id.registry.tellaria.example/party/P-04', 'https://id.registry.tellaria.example/baunit/B-101', ARRAY['https://id.registry.tellaria.example/source/M-2027-0102']::text[], NULL, 310000, 'EUR', 3.4, 1, 'https://tech-itc-universitytwente.github.io/ladm-part2-bblocks/def/codelist/LA_MortgageType#linear', ARRAY['https://id.registry.tellaria.example/rrr/R-0012']::text[], '2027-03-15T10:30:00Z'::timestamptz, NULL, 'https://id.registry.tellaria.example/source/M-2027-0102', NULL, NULL);
COMMIT;
