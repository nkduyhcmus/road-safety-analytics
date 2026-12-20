\set ON_ERROR_STOP on

-- 1. Create database if it does not exist
SELECT 'CREATE DATABASE road_safety OWNER postgres ENCODING ''UTF8'''
WHERE NOT EXISTS (
    SELECT 1
    FROM pg_database
    WHERE datname = 'road_safety'
)
\gexec

-- 2. Connect to database
\c road_safety

-- 3. Create staging schema and tables
\ir 01_create_staging_schema.sql