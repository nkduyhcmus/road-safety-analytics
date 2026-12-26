-- Count rows in each staging table
SELECT
    'collisions' AS ten_bang,
    COUNT(*) AS so_dong
FROM staging.collisions

UNION ALL

SELECT
    'vehicles' AS ten_bang,
    COUNT(*) AS so_dong
FROM staging.vehicles

UNION ALL

SELECT
    'casualties' AS ten_bang,
    COUNT(*) AS so_dong
FROM staging.casualties;


-- Count rows with missing primary key values
SELECT
    'collisions' AS ten_bang,
    COUNT(*) AS dong_thieu
FROM staging.collisions
WHERE NULLIF(BTRIM(collision_index), '') IS NULL

UNION ALL

SELECT
    'vehicles' AS ten_bang,
    COUNT(*) AS dong_thieu
FROM staging.vehicles
WHERE NULLIF(BTRIM(collision_index), '') IS NULL
    OR NULLIF(BTRIM(vehicle_reference), '') IS NULL

UNION ALL

SELECT
    'casualties' AS ten_bang,
    COUNT(*) AS dong_thieu
FROM staging.casualties
WHERE NULLIF(BTRIM(collision_index), '') IS NULL
    OR NULLIF(BTRIM(casualty_reference), '') IS NULL;


-- Count duplicate primary key groups
SELECT
    'collisions' AS ten_bang,
    COUNT(*) AS so_nhom_trung
FROM (
    SELECT
        collision_index
    FROM staging.collisions
    WHERE NULLIF(BTRIM(collision_index), '') IS NOT NULL
    GROUP BY collision_index
    HAVING COUNT(*) > 1
) AS duplicate_key

UNION ALL

SELECT
    'vehicles' AS ten_bang,
    COUNT(*) AS so_nhom_trung
FROM (
    SELECT
        collision_index,
        vehicle_reference
    FROM staging.vehicles
    WHERE NULLIF(BTRIM(collision_index), '') IS NOT NULL
        AND NULLIF(BTRIM(vehicle_reference), '') IS NOT NULL
    GROUP BY collision_index, vehicle_reference
    HAVING COUNT(*) > 1
) AS duplicate_key

UNION ALL

SELECT
    'casualties' AS ten_bang,
    COUNT(*) AS so_nhom_trung
FROM (
    SELECT
        collision_index,
        casualty_reference
    FROM staging.casualties
    WHERE NULLIF(BTRIM(collision_index), '') IS NOT NULL
        AND NULLIF(BTRIM(casualty_reference), '') IS NOT NULL
    GROUP BY collision_index, casualty_reference
    HAVING COUNT(*) > 1
) AS duplicate_key;


-- Count rows with missing foreign key values
SELECT
    'vehicles -> collisions' AS fk,
    COUNT(*) AS missing_fk_rows
FROM staging.vehicles
WHERE NULLIF(BTRIM(collision_index), '') IS NULL

UNION ALL

SELECT
    'casualties -> collisions' AS fk,
    COUNT(*) AS missing_fk_rows
FROM staging.casualties
WHERE NULLIF(BTRIM(collision_index), '') IS NULL

UNION ALL

SELECT
    'casualties -> vehicles' AS fk,
    COUNT(*) AS missing_fk_rows
FROM staging.casualties
WHERE NULLIF(BTRIM(collision_index), '') IS NULL
    OR NULLIF(BTRIM(vehicle_reference), '') IS NULL;


-- Count rows with complete foreign keys but no matching parent record
SELECT
    'vehicles -> collisions' AS fk,
    COUNT(*) AS orphan_rows
FROM staging.vehicles AS v
LEFT JOIN staging.collisions AS c
    ON c.collision_index = v.collision_index
WHERE NULLIF(BTRIM(v.collision_index), '') IS NOT NULL
    AND c.collision_index IS NULL

UNION ALL

SELECT
    'casualties -> collisions' AS fk,
    COUNT(*) AS orphan_rows
FROM staging.casualties AS cas
LEFT JOIN staging.collisions AS col
    ON cas.collision_index = col.collision_index
WHERE NULLIF(BTRIM(cas.collision_index), '') IS NOT NULL
    AND col.collision_index IS NULL

UNION ALL

SELECT
    'casualties -> vehicles' AS fk,
    COUNT(*) AS orphan_rows
FROM staging.casualties AS c
LEFT JOIN staging.vehicles AS v
    ON c.collision_index = v.collision_index
    AND c.vehicle_reference = v.vehicle_reference
WHERE NULLIF(BTRIM(c.collision_index), '') IS NOT NULL
    AND NULLIF(BTRIM(c.vehicle_reference), '') IS NOT NULL
    AND v.vehicle_reference IS NULL;


-- Validate the number of matching vehicles per casualty
WITH vehicles_matches AS (
    SELECT
        c.collision_index,
        c.casualty_reference,
        COUNT(v.vehicle_reference) AS matched_vehicles
    FROM staging.casualties AS c
    LEFT JOIN staging.vehicles AS v
        ON c.collision_index = v.collision_index
        AND c.vehicle_reference = v.vehicle_reference
    GROUP BY c.collision_index, c.casualty_reference
)
SELECT
    COUNT(*) FILTER (WHERE matched_vehicles = 0) AS zero_match,
    COUNT(*) FILTER (WHERE matched_vehicles = 1) AS single_match,
    COUNT(*) FILTER (WHERE matched_vehicles > 1) AS multiple_matches,
    COUNT(*) AS total_casualties
FROM vehicles_matches;


-- Check consistency between collision_year and collision date.
SELECT collision_index, collision_year, date
FROM staging.collisions
WHERE collision_year::INT IS DISTINCT FROM
      EXTRACT(YEAR FROM TO_DATE(NULLIF(BTRIM(date), ''), 'DD/MM/YYYY'));
