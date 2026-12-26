-- How many collisions orrcured each year?
SELECT 
    collision_year AS nam,
    COUNT(*) AS so_vu
FROM staging.collisions
GROUP BY collision_year
ORDER BY collision_year;

-- How many collisions orrcured each month?
WITH converted AS (
    SELECT 
        TO_DATE(NULLIF(BTRIM(date), ''), 'DD/MM/YYYY') AS converted_date
    FROM staging.collisions
),
monthly AS (
    SELECT
        EXTRACT(YEAR FROM converted_date) AS nam,
        EXTRACT(MONTH FROM converted_date) AS thang,
        COUNT(*) AS so_vu
    FROM converted
    GROUP BY nam, thang
)
SELECT 
    nam, 
    SUM(so_vu) AS tong_vu
FROM monthly
GROUP BY nam
ORDER BY nam;

-- Cross-check annual and monthly collision counts
WITH q1 AS(
    SELECT 
        collision_year::INT AS nam,
        COUNT(*) AS so_vu
    FROM staging.collisions
    GROUP BY nam
),
converted AS (
    SELECT 
        TO_DATE(NULLIF(BTRIM(date), ''), 'DD/MM/YYYY') AS converted_date
    FROM staging.collisions
),
monthly AS (
    SELECT
        EXTRACT(YEAR FROM converted_date) AS nam,
        EXTRACT(MONTH FROM converted_date) AS thang,
        COUNT(*) AS so_vu
    FROM converted
    GROUP BY nam, thang
),
q2 AS(
    SELECT 
        nam, 
        SUM(so_vu) AS tong_vu
    FROM monthly
    GROUP BY nam
)
SELECT
    COALESCE(q1.nam, q2.nam) AS nam, 
    q1.so_vu,
    q2.tong_vu
FROM q1
FULL OUTER JOIN q2
    ON q2.nam = q1.nam
WHERE q1.so_vu IS DISTINCT FROM q2.tong_vu
ORDER BY nam;

-- Which six-hour time slot had the most collisions?
WITH converted AS (
    SELECT 
        CASE
            WHEN BTRIM(time) ~ '^([01][0-9]|2[0-3]):[0-5][0-9]$'
            THEN BTRIM(time)::TIME
            ELSE NULL
        END AS converted_time
    FROM staging.collisions
)
SELECT
    CASE
        WHEN converted_time IS NULL THEN 'Không rõ'
        WHEN converted_time < TIME '06:00' THEN '0h -> 6h'
        WHEN converted_time < TIME '12:00' THEN '6h -> 12h'
        WHEN converted_time < TIME '18:00' THEN '12h -> 18h'
        ELSE '18h -> 24h'
    END AS khung_gio,
    COUNT(*) AS tong_so_vu
FROM converted
GROUP BY khung_gio
ORDER BY tong_so_vu DESC;

-- Which collisions had at least 5 casualties?
SELECT
    collision_index,
    COUNT(*) AS tong_nan_nhan
FROM staging.casualties
GROUP BY collision_index
HAVING COUNT(*) >= 5
ORDER BY tong_nan_nhan DESC
LIMIT 5;

SELECT COUNT(*)
FROM staging.casualties
WHERE collision_index = '2023520300610';

-- How many collisions and casualties occurred each year, and how many casualties were recorded per 100 collisions?
SELECT 
    col.collision_year AS nam,
    COUNT(DISTINCT col.collision_index) AS so_vu,
    COUNT(cas.casualty_reference) AS so_nan_nhan,
    ROUND(
        100.0 * COUNT(cas.casualty_reference) / COUNT(DISTINCT col.collision_index), 
        2
    ) AS nan_nhan_tren_100_vu
FROM staging.collisions AS col 
LEFT OUTER JOIN staging.casualties AS cas 
    ON col.collision_index = cas.collision_index
GROUP BY col.collision_year;
