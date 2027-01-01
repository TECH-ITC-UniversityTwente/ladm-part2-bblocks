-- Generated from the Tellaria scenario of the LADM Part 2 building blocks. Informative example, not part of ISO 19152.

-- Test stand-in for PostGIS, used only where PostGIS is not installed. Geometry is kept as GeoJSON (jsonb).
CREATE OR REPLACE FUNCTION public.ST_GeomFromGeoJSON(t text) RETURNS jsonb LANGUAGE sql IMMUTABLE AS $$ SELECT t::jsonb $$;
CREATE OR REPLACE FUNCTION public.ST_SetSRID(g jsonb, srid integer) RETURNS jsonb LANGUAGE sql IMMUTABLE AS $$ SELECT g $$;
CREATE OR REPLACE FUNCTION public.ST_AsGeoJSON(g jsonb, d integer, o integer) RETURNS text LANGUAGE sql IMMUTABLE AS $$ SELECT g::text $$;
