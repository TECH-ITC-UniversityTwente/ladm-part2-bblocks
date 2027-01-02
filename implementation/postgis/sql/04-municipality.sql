-- Generated from the Tellaria scenario of the LADM Part 2 building blocks. Informative example, not part of ISO 19152.

-- Schema of one steward. Every steward gets the same tables and uses the ones it needs: in Tellaria the
-- Registry holds parties, BAUnits, RRRs and deeds; the Cadastre spatial units and surveys; the Municipality
-- permits, decisions and public-law restrictions with their zones.
-- References inside the schema are foreign keys to municipality.object; references to other stewards are URIs
-- without a foreign key, because another agency's database cannot be referenced. See municipality.dangling_reference.
CREATE SCHEMA municipality;

CREATE TABLE municipality.object (            -- identifiers minted by this steward; never reused
    id           text PRIMARY KEY CHECK (id LIKE 'https://id.ashford.tellaria.example/%'),
    feature_type text NOT NULL
);

CREATE TABLE municipality.party (
    id        text NOT NULL REFERENCES municipality.object (id),
    version   integer NOT NULL DEFAULT 1,
    pid_ns    text NOT NULL, pid_local text NOT NULL,
    party_type text REFERENCES codelist.concept (uri) NOT NULL,
    name      text,
    ext_pid   jsonb,                    -- array of Oid; pseudonymous identifiers of the Base registers
    roles     text[],                   -- LA_PartyRoleType concept URIs
    units     text[],                   -- baunitAsParty
    group_id_ns text, group_id_local text,
    group_type text REFERENCES codelist.concept (uri),
    begin_lifespan  timestamptz,
    end_lifespan    timestamptz,
    begin_event     text NOT NULL,      -- URI of the LA_Source that started this version (may be another steward's)
    end_event       text,
    derived_from    text[],             -- lineage across identifiers (prov:wasDerivedFrom)
    lifespan        tstzrange GENERATED ALWAYS AS (tstzrange(begin_lifespan, end_lifespan)) STORED,
    CHECK (end_lifespan IS NULL OR end_event IS NOT NULL),
    PRIMARY KEY (id, version),
    EXCLUDE USING gist (id WITH =, lifespan WITH &&)
);
CREATE TABLE municipality.party_member (
    group_id  text NOT NULL, version integer NOT NULL,
    position  integer NOT NULL,
    party     text NOT NULL,
    share_num integer, share_den integer CHECK (share_den > 0),
    PRIMARY KEY (group_id, version, position),
    FOREIGN KEY (group_id, version) REFERENCES municipality.party (id, version)
);

CREATE TABLE municipality.baunit (
    id        text NOT NULL REFERENCES municipality.object (id),
    version   integer NOT NULL DEFAULT 1,
    uid_ns    text NOT NULL, uid_local text NOT NULL,
    name      text,
    baunit_type text REFERENCES codelist.concept (uri) NOT NULL,
    su        text[],                   -- version URIs of spatial units, usually another steward's
    rrr       text[],
    sources   text[],
    begin_lifespan  timestamptz,
    end_lifespan    timestamptz,
    begin_event     text NOT NULL,      -- URI of the LA_Source that started this version (may be another steward's)
    end_event       text,
    derived_from    text[],             -- lineage across identifiers (prov:wasDerivedFrom)
    lifespan        tstzrange GENERATED ALWAYS AS (tstzrange(begin_lifespan, end_lifespan)) STORED,
    CHECK (end_lifespan IS NULL OR end_event IS NOT NULL),
    PRIMARY KEY (id, version),
    EXCLUDE USING gist (id WITH =, lifespan WITH &&)
);

CREATE TABLE municipality.rrr (
    id            text NOT NULL REFERENCES municipality.object (id),
    version       integer NOT NULL DEFAULT 1,
    feature_type  text NOT NULL CHECK (feature_type IN ('LA_Right', 'LA_Restriction', 'LA_Responsibility', 'LA_Mortgage')),
    rid_ns        text NOT NULL, rid_local text NOT NULL,
    rrr_type text REFERENCES codelist.concept (uri) NOT NULL,
    description   text,
    share_num     integer, share_den integer CHECK (share_den > 0),
    share_check   boolean,
    time_spec     text,
    party         text,
    unit          text NOT NULL,
    sources       text[] NOT NULL CHECK (cardinality(sources) >= 1),
    party_required boolean,
    amount_value  numeric, amount_currency char(3),
    interest_rate numeric, ranking integer,
    mortgage_type text REFERENCES codelist.concept (uri),
    encumbered_rights text[],
    begin_lifespan  timestamptz,
    end_lifespan    timestamptz,
    begin_event     text NOT NULL,      -- URI of the LA_Source that started this version (may be another steward's)
    end_event       text,
    derived_from    text[],             -- lineage across identifiers (prov:wasDerivedFrom)
    lifespan        tstzrange GENERATED ALWAYS AS (tstzrange(begin_lifespan, end_lifespan)) STORED,
    CHECK (end_lifespan IS NULL OR end_event IS NOT NULL),
    PRIMARY KEY (id, version),
    EXCLUDE USING gist (id WITH =, lifespan WITH &&)
);

CREATE TABLE municipality.admin_source (
    id            text PRIMARY KEY REFERENCES municipality.object (id),
    sid_ns        text NOT NULL, sid_local text NOT NULL,
    source_type text REFERENCES codelist.concept (uri) NOT NULL,
    availability_status text REFERENCES codelist.concept (uri) NOT NULL,
    submission timestamptz, acceptance timestamptz, recordation timestamptz, life_span_stamp timestamptz,
    maintype      text,
    text_uri      text, root_of_title boolean,
    conveyancer   text[] NOT NULL CHECK (cardinality(conveyancer) >= 1)
);

CREATE TABLE municipality.spatial_source (
    id            text PRIMARY KEY REFERENCES municipality.object (id),
    sid_ns        text NOT NULL, sid_local text NOT NULL,
    source_type text REFERENCES codelist.concept (uri) NOT NULL,
    availability_status text REFERENCES codelist.concept (uri) NOT NULL,
    submission timestamptz, acceptance timestamptz, recordation timestamptz
);

CREATE TABLE municipality.spatial_unit (
    id            text NOT NULL REFERENCES municipality.object (id),
    version       integer NOT NULL DEFAULT 1,
    feature_type  text NOT NULL CHECK (feature_type IN ('LA_SpatialUnit', 'LA_LegalSpaceParcel', 'LA_LegalSpaceBuildingUnit')),
    suid_ns       text NOT NULL, suid_local text NOT NULL,
    label         text,
    use_type      text[],                          -- LA_ParcelUseType (parcels)
    bu_type text REFERENCES codelist.concept (uri),                             -- LA_BuildingUnitType (building units)
    area_size     numeric, area_type text REFERENCES codelist.concept (uri),
    dimension text REFERENCES codelist.concept (uri),
    surface_relation text REFERENCES codelist.concept (uri),
    ext_address   text[], level text, ext_physical_bu text,
    coord_ref_sys text,
    geom          geometry(Polygon, 25832),
    begin_lifespan  timestamptz,
    end_lifespan    timestamptz,
    begin_event     text NOT NULL,      -- URI of the LA_Source that started this version (may be another steward's)
    end_event       text,
    derived_from    text[],             -- lineage across identifiers (prov:wasDerivedFrom)
    lifespan        tstzrange GENERATED ALWAYS AS (tstzrange(begin_lifespan, end_lifespan)) STORED,
    CHECK (end_lifespan IS NULL OR end_event IS NOT NULL),
    PRIMARY KEY (id, version),
    EXCLUDE USING gist (id WITH =, lifespan WITH &&)
);
CREATE INDEX ON municipality.spatial_unit USING gist (geom);

-- ------------------------------------------------------------------ views that publish features
CREATE VIEW municipality.feature AS
SELECT p.id, p.version, jsonb_build_object(
    'type', 'Feature', 'featureType', CASE WHEN p.group_type IS NULL THEN 'LA_Party' ELSE 'LA_GroupParty' END, 'id', p.id,
    'versionId', p.id || '/v/' || p.version,
    'geometry', NULL, 'place', NULL, 'time', NULL,
    'properties', jsonb_strip_nulls(jsonb_build_object(
        'pID', jsonb_build_object('namespace', p.pid_ns, 'localId', p.pid_local), 'type', p.party_type, 'name', p.name,
        'extPID', p.ext_pid, 'role', to_jsonb(p.roles), 'unit', to_jsonb(p.units),
        'groupID', CASE WHEN p.group_id_ns IS NOT NULL THEN jsonb_build_object('namespace', p.group_id_ns, 'localId', p.group_id_local) END,
        'groupType', p.group_type,
        'parties', (SELECT jsonb_agg(jsonb_strip_nulls(jsonb_build_object('party', m.party,
                        'share', CASE WHEN m.share_num IS NOT NULL THEN jsonb_build_object('numerator', m.share_num, 'denominator', m.share_den) END))
                        ORDER BY m.position)
                    FROM municipality.party_member m WHERE m.group_id = p.id AND m.version = p.version),
        'beginLifespanVersion', ladm_ts(p.begin_lifespan), 'endLifespanVersion', ladm_ts(p.end_lifespan),
        'beginEvent', p.begin_event, 'endEvent', p.end_event, 'derivedFrom', to_jsonb(p.derived_from)))) AS feature
FROM municipality.party p
UNION ALL
SELECT b.id, b.version, jsonb_build_object(
    'type', 'Feature', 'featureType', 'LA_BAUnit', 'id', b.id, 'versionId', b.id || '/v/' || b.version, 'geometry', NULL, 'place', NULL, 'time', NULL,
    'properties', jsonb_strip_nulls(jsonb_build_object(
        'uID', jsonb_build_object('namespace', b.uid_ns, 'localId', b.uid_local), 'name', b.name, 'type', b.baunit_type,
        'su', to_jsonb(b.su), 'rrr', to_jsonb(b.rrr), 'source', to_jsonb(b.sources),
        'beginLifespanVersion', ladm_ts(b.begin_lifespan), 'endLifespanVersion', ladm_ts(b.end_lifespan),
        'beginEvent', b.begin_event, 'endEvent', b.end_event, 'derivedFrom', to_jsonb(b.derived_from))))
FROM municipality.baunit b
UNION ALL
SELECT r.id, r.version, jsonb_build_object(
    'type', 'Feature', 'featureType', r.feature_type, 'id', r.id, 'versionId', r.id || '/v/' || r.version, 'geometry', NULL, 'place', NULL, 'time', NULL,
    'properties', jsonb_strip_nulls(jsonb_build_object(
        'rID', jsonb_build_object('namespace', r.rid_ns, 'localId', r.rid_local), 'type', r.rrr_type, 'description', r.description,
        'share', CASE WHEN r.share_num IS NOT NULL THEN jsonb_build_object('numerator', r.share_num, 'denominator', r.share_den) END,
        'shareCheck', r.share_check, 'timeSpec', r.time_spec, 'partyRequired', r.party_required,
        'amount', CASE WHEN r.amount_value IS NOT NULL THEN jsonb_build_object('value', r.amount_value, 'currency', r.amount_currency) END,
        'interestRate', r.interest_rate, 'ranking', r.ranking, 'mortgageType', r.mortgage_type, 'right', to_jsonb(r.encumbered_rights),
        'party', r.party, 'unit', r.unit, 'source', to_jsonb(r.sources),
        'beginLifespanVersion', ladm_ts(r.begin_lifespan), 'endLifespanVersion', ladm_ts(r.end_lifespan),
        'beginEvent', r.begin_event, 'endEvent', r.end_event, 'derivedFrom', to_jsonb(r.derived_from))))
FROM municipality.rrr r
UNION ALL
SELECT a.id, 1, jsonb_build_object(
    'type', 'Feature', 'featureType', 'LA_AdministrativeSource', 'id', a.id, 'geometry', NULL, 'place', NULL, 'time', NULL,
    'properties', jsonb_strip_nulls(jsonb_build_object(
        'sID', jsonb_build_object('namespace', a.sid_ns, 'localId', a.sid_local), 'type', a.source_type,
        'availabilityStatus', a.availability_status, 'submission', ladm_ts(a.submission), 'acceptance', ladm_ts(a.acceptance),
        'recordation', ladm_ts(a.recordation), 'lifeSpanStamp', ladm_ts(a.life_span_stamp), 'maintype', a.maintype,
        'text', a.text_uri, 'rootOfTitle', a.root_of_title, 'conveyancer', to_jsonb(a.conveyancer))))
FROM municipality.admin_source a
UNION ALL
SELECT ss.id, 1, jsonb_build_object(
    'type', 'Feature', 'featureType', 'LA_SpatialSource', 'id', ss.id, 'geometry', NULL, 'place', NULL, 'time', NULL,
    'properties', jsonb_strip_nulls(jsonb_build_object(
        'sID', jsonb_build_object('namespace', ss.sid_ns, 'localId', ss.sid_local), 'type', ss.source_type,
        'availabilityStatus', ss.availability_status, 'submission', ladm_ts(ss.submission), 'acceptance', ladm_ts(ss.acceptance),
        'recordation', ladm_ts(ss.recordation))))
FROM municipality.spatial_source ss
UNION ALL
SELECT u.id, u.version, jsonb_strip_nulls(jsonb_build_object('coordRefSys', u.coord_ref_sys)) || jsonb_build_object(
    'type', 'Feature', 'featureType', u.feature_type, 'id', u.id, 'versionId', u.id || '/v/' || u.version, 'geometry', NULL,
    'place', ST_AsGeoJSON(u.geom, 9, 0)::jsonb, 'time', NULL,
    'properties', jsonb_strip_nulls(jsonb_build_object(
        'suID', jsonb_build_object('namespace', u.suid_ns, 'localId', u.suid_local), 'label', u.label,
        'type', CASE u.feature_type WHEN 'LA_LegalSpaceParcel' THEN to_jsonb(u.use_type) WHEN 'LA_LegalSpaceBuildingUnit' THEN to_jsonb(u.bu_type) END,
        'area', CASE WHEN u.area_size IS NOT NULL THEN jsonb_build_array(jsonb_build_object('areaSize', u.area_size, 'type', u.area_type)) END,
        'dimension', u.dimension, 'surfaceRelation', u.surface_relation, 'extAddressID', to_jsonb(u.ext_address),
        'level', u.level, 'extPhysicalBuildingUnitID', u.ext_physical_bu,
        'beginLifespanVersion', ladm_ts(u.begin_lifespan), 'endLifespanVersion', ladm_ts(u.end_lifespan),
        'beginEvent', u.begin_event, 'endEvent', u.end_event, 'derivedFrom', to_jsonb(u.derived_from))))
FROM municipality.spatial_unit u;

-- The steward's data as one feature collection (what an OGC API - Features service would publish).
CREATE FUNCTION municipality.collection() RETURNS jsonb LANGUAGE sql STABLE AS $$
    SELECT jsonb_build_object('type', 'FeatureCollection', 'features', coalesce(jsonb_agg(feature ORDER BY id, version), '[]'::jsonb))
    FROM municipality.feature
$$;

-- References from this steward's data to identifiers under its own domain that it never minted.
CREATE VIEW municipality.dangling_reference AS
WITH refs AS (
    SELECT f.id, v #>> '{}' AS ref FROM municipality.feature f, jsonb_each(f.feature -> 'properties') e(k, v)
    WHERE jsonb_typeof(v) = 'string' AND k IN ('party', 'unit', 'beginEvent', 'endEvent')
    UNION ALL
    SELECT f.id, x FROM municipality.feature f, jsonb_each(f.feature -> 'properties') e(k, v), jsonb_array_elements_text(v) x
    WHERE jsonb_typeof(v) = 'array' AND k IN ('source', 'conveyancer', 'unit', 'su', 'rrr', 'right', 'derivedFrom'))
SELECT id, ref FROM refs
WHERE ref LIKE 'https://id.ashford.tellaria.example/%' AND regexp_replace(ref, '/v/[0-9]+$', '') NOT IN (SELECT id FROM municipality.object);

-- ISO 19152-1 gives a BAUnit 1..* RRRs (unitRrr), but the RRR holds the reference ('unit'), so the multiplicity is
-- a rule on the data: every current BAUnit needs at least one current RRR. Lists those that have none. An agency
-- checks its own BAUnits against its own RRRs; in Tellaria no agency holds RRRs on another agency's BAUnits.
CREATE VIEW municipality.baunit_without_rrr AS
SELECT b.id, b.version FROM municipality.baunit b
WHERE b.end_lifespan IS NULL
  AND NOT EXISTS (SELECT 1 FROM municipality.rrr r WHERE r.unit = b.id AND r.end_lifespan IS NULL);
