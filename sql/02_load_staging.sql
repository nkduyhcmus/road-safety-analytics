\set ON_ERROR_STOP on 

BEGIN;

TRUNCATE TABLE
    staging.collisions,
    staging.vehicles,
    staging.casualties;

\copy staging.collisions FROM 'data/raw/dft-road-casualty-statistics-collision-last-5-years.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy staging.vehicles FROM 'data/raw/dft-road-casualty-statistics-vehicle-last-5-years.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy staging.casualties FROM 'data/raw/dft-road-casualty-statistics-casualty-last-5-years.csv' WITH (FORMAT CSV, HEADER TRUE)

\ir 03_validate_staging.sql

COMMIT;