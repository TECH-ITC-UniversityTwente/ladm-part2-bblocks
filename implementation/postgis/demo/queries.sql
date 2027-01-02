-- Demo queries for the PostGIS example of the LADM Part 2 building blocks (informative, not part of ISO 19152).
-- Run them in pgAdmin (Query Tool) on the database that test/run.py --keep leaves behind.
-- Each query returns one json value; open the cell in pgAdmin to see it formatted. (json, not jsonb, keeps
-- the keys in the order written.)
--
-- Change the values in the first CTE (p) of each query:
--   key   a local identifier (see the lists at the end of this file)
--   at    NULL for the versions that have not ended, or a moment in time, e.g. '2027-03-01' (before the
--         subdivision of A-104) or '2027-08-01' (after it). The scenario's events happen during 2027.
--   lang  'en' or 'fr' for code list labels (French exists for the Tellaria values only; others fall back to English)
--
-- In Tellaria each agency has its own database. Here the three schemas share one database, so the joins that
-- cross schemas (Registry to Cadastre by URI, Municipality to Cadastre by geometry) stand for what a client
-- would do across the agencies' services.


-- =====================================================================================================
-- 1. The RRRs of a spatial unit or of a BAUnit
--    key = a spatial unit of the Cadastre (A-102, A-104, U-106-1, A-109) or a BAUnit of the Registry (B-102;
--          B-105 has two spatial units, the house A-105 and the garden A-109)
--    Returns the spatial units, the BAUnits that refer to them with their rights, restrictions and
--    responsibilities, and the public-law restrictions of the Municipality whose zone overlaps them.
-- =====================================================================================================
WITH p AS (
    SELECT 'A-102'::text AS key, NULL::timestamptz AS at, 'en'::text AS lang
),
lbl AS (                                -- code list labels: requested language, else English, else the code
    SELECT c.uri, coalesce(l.label, e.label, c.notation) AS label
    FROM codelist.concept c
    CROSS JOIN p
    LEFT JOIN codelist.label l ON l.uri = c.uri AND l.lang = p.lang
    LEFT JOIN codelist.label e ON e.uri = c.uri AND e.lang = 'en'
),
su0 AS (                                -- the spatial unit named by the key (Cadastre)
    SELECT s.* FROM cadastre.spatial_unit s, p
    WHERE s.suid_local = p.key
      AND ((p.at IS NULL AND s.end_lifespan IS NULL) OR s.lifespan @> p.at)
),
bu AS (                                 -- BAUnits named by the key, or referring to a version of that spatial unit
    SELECT b.* FROM registry.baunit b, p
    WHERE ((p.at IS NULL AND b.end_lifespan IS NULL) OR b.lifespan @> p.at)
      AND (b.uid_local = p.key
           OR EXISTS (SELECT 1 FROM unnest(b.su) AS u(ref) JOIN su0 ON regexp_replace(u.ref, '/v/[0-9]+$', '') = su0.id))
),
su AS (                                 -- all spatial units involved: the one named, and those of the BAUnits
    SELECT s.* FROM cadastre.spatial_unit s, p
    WHERE ((p.at IS NULL AND s.end_lifespan IS NULL) OR s.lifespan @> p.at)
      AND (s.id IN (SELECT id FROM su0)
           OR EXISTS (SELECT 1 FROM bu, unnest(bu.su) AS u(ref) WHERE regexp_replace(u.ref, '/v/[0-9]+$', '') = s.id))
),
rrr AS (                                -- the RRRs of those BAUnits (Registry)
    SELECT r.unit, r.rid_local, json_build_object(
               'id', r.id,
               'featureType', r.feature_type,
               'type', json_build_object('uri', r.rrr_type, 'label', t.label),
               'share', CASE WHEN r.share_den IS NOT NULL THEN r.share_num || '/' || r.share_den END,
               'amount', CASE WHEN r.amount_value IS NOT NULL THEN r.amount_value || ' ' || r.amount_currency END,
               'party', json_build_object('id', r.party, 'name', pa.name, 'party_type', pa.party_type),
               'beginLifespanVersion', r.begin_lifespan,
               'endLifespanVersion', r.end_lifespan,
               'beginEvent', r.begin_event) AS j
    FROM registry.rrr r
    CROSS JOIN p
    JOIN bu ON bu.id = r.unit
    LEFT JOIN lbl t ON t.uri = r.rrr_type
    LEFT JOIN registry.party pa ON pa.id = r.party
          AND ((p.at IS NULL AND pa.end_lifespan IS NULL) OR pa.lifespan @> p.at)
    WHERE (p.at IS NULL AND r.end_lifespan IS NULL) OR r.lifespan @> p.at
),
plr AS (                                -- public-law restrictions whose zone overlaps a spatial unit (Municipality)
    SELECT DISTINCT ON (r.id, su.id) json_build_object(
               'id', r.id,
               'featureType', r.feature_type,
               'type', json_build_object('uri', r.rrr_type, 'label', t.label),
               'zone', z.id,
               'spatialUnit', su.id,
               'overlapSquareMetres', round(ST_Area(ST_Intersection(z.geom, su.geom))::numeric, 1)) AS j
    FROM su
    CROSS JOIN p
    JOIN municipality.spatial_unit z
         ON ST_Intersects(z.geom, su.geom) AND ST_Area(ST_Intersection(z.geom, su.geom)) > 0
        AND ((p.at IS NULL AND z.end_lifespan IS NULL) OR z.lifespan @> p.at)
    JOIN municipality.baunit zb
         ON EXISTS (SELECT 1 FROM unnest(zb.su) AS u(ref) WHERE regexp_replace(u.ref, '/v/[0-9]+$', '') = z.id)
        AND ((p.at IS NULL AND zb.end_lifespan IS NULL) OR zb.lifespan @> p.at)
    JOIN municipality.rrr r
         ON r.unit = zb.id
        AND ((p.at IS NULL AND r.end_lifespan IS NULL) OR r.lifespan @> p.at)
    LEFT JOIN lbl t ON t.uri = r.rrr_type
)
SELECT json_strip_nulls(json_build_object(
    'key', p.key,
    'asAt', coalesce(p.at::text, 'versions not ended'),
    'spatialUnits', (SELECT json_agg(json_build_object(
                         'id', s.id, 'suID', s.suid_local, 'featureType', s.feature_type,
                         'areaSquareMetres', round(ST_Area(s.geom)::numeric, 1)) ORDER BY s.suid_local) FROM su s),
    'baunits', (SELECT json_agg(json_build_object(
                    'id', b.id, 'uID', b.uid_local, 'name', b.name,
                    'rrr', coalesce((SELECT json_agg(r.j ORDER BY r.rid_local) FROM rrr r WHERE r.unit = b.id), '[]'::json))
                    ORDER BY b.uid_local) FROM bu b),
    'publicLawRestrictions', (SELECT json_agg(j) FROM plr)
)) AS result
FROM p;


-- =====================================================================================================
-- 2. The parties of an RRR
--    key = an RRR of the Registry (R-0002: a group of two owners; R-0013: a mortgage; R-0016: a right of
--    way held by the owner of B-105, a BAUnit as party)
--    Returns the party with its type, roles and pseudonymous identifiers; for a group party its members
--    and their shares; and the sources of the RRR with the conveyancers who drew them up.
-- =====================================================================================================
WITH p AS (
    SELECT 'R-0002'::text AS key, NULL::timestamptz AS at, 'en'::text AS lang
),
lbl AS (
    SELECT c.uri, coalesce(l.label, e.label, c.notation) AS label
    FROM codelist.concept c
    CROSS JOIN p
    LEFT JOIN codelist.label l ON l.uri = c.uri AND l.lang = p.lang
    LEFT JOIN codelist.label e ON e.uri = c.uri AND e.lang = 'en'
),
r AS (
    SELECT r.* FROM registry.rrr r, p
    WHERE r.rid_local = p.key
      AND ((p.at IS NULL AND r.end_lifespan IS NULL) OR r.lifespan @> p.at)
),
pty AS (                                -- every party version valid at the chosen moment
    SELECT pa.* FROM registry.party pa, p
    WHERE (p.at IS NULL AND pa.end_lifespan IS NULL) OR pa.lifespan @> p.at
)
SELECT json_strip_nulls(json_build_object(
    'rrr', r.id,
    'featureType', r.feature_type,
    'type', json_build_object('uri', r.rrr_type, 'label', (SELECT label FROM lbl WHERE uri = r.rrr_type)),
    'share', CASE WHEN r.share_den IS NOT NULL THEN r.share_num || '/' || r.share_den END,
    'unit', r.unit,
    'party', json_build_object(
        'id', pa.id,
        'pID', pa.pid_local,
        'name', pa.name,
        'type', json_build_object('uri', pa.party_type, 'label', (SELECT label FROM lbl WHERE uri = pa.party_type)),
        'groupType', CASE WHEN pa.group_type IS NOT NULL THEN json_build_object(
                         'uri', pa.group_type, 'label', (SELECT label FROM lbl WHERE uri = pa.group_type)) END,
        'roles', (SELECT json_agg(l.label) FROM unnest(pa.roles) AS ro(uri) JOIN lbl l ON l.uri = ro.uri),
        'extPID', pa.ext_pid,
        'baunits', pa.units,              -- for a BAUnit as party: the BAUnit(s) it stands for
        'members', (SELECT json_agg(json_build_object(
                           'id', m.party,
                           'name', mp.name,
                           'type', (SELECT label FROM lbl WHERE uri = mp.party_type),
                           'share', m.share_num || '/' || m.share_den,
                           'extPID', mp.ext_pid) ORDER BY m.position)
                    FROM registry.party_member m
                    LEFT JOIN pty mp ON mp.id = m.party
                    WHERE m.group_id = pa.id AND m.version = pa.version)),
    'sources', (SELECT json_agg(json_build_object(
                       'id', s.id,
                       'type', (SELECT label FROM lbl WHERE uri = s.source_type),
                       'recordation', s.recordation,
                       'conveyancers', (SELECT json_agg(json_build_object('id', c.uri, 'name', cp.name))
                                        FROM unnest(s.conveyancer) AS c(uri) LEFT JOIN pty cp ON cp.id = c.uri))
                       ORDER BY s.recordation)
                FROM unnest(r.sources) AS rs(uri) JOIN registry.admin_source s ON s.id = rs.uri)
)) AS result
FROM r
LEFT JOIN pty pa ON pa.id = r.party;


-- =====================================================================================================
-- 3. Look-ups for choosing keys
-- =====================================================================================================
-- Spatial units of the Cadastre and the zones of the Municipality, with their lifespans
SELECT 'cadastre' AS steward, suid_local, feature_type, begin_lifespan, end_lifespan FROM cadastre.spatial_unit
UNION ALL
SELECT 'municipality', suid_local, feature_type, begin_lifespan, end_lifespan FROM municipality.spatial_unit
ORDER BY 1, 2;

-- RRRs of the Registry, with their BAUnit and party
SELECT r.rid_local, r.feature_type, b.uid_local AS baunit, pa.name AS party, r.begin_lifespan, r.end_lifespan
FROM registry.rrr r
LEFT JOIN registry.baunit b ON b.id = r.unit
LEFT JOIN registry.party pa ON pa.id = r.party
ORDER BY r.rid_local;

-- The map: parcels, building units and zones as geometry (pgAdmin shows them in the Geometry Viewer)
SELECT 'cadastre' AS steward, suid_local, feature_type, geom FROM cadastre.spatial_unit WHERE end_lifespan IS NULL
UNION ALL
SELECT 'municipality', suid_local, feature_type, geom FROM municipality.spatial_unit WHERE end_lifespan IS NULL;
