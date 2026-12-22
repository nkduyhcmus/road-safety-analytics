SELECT 'collisions' AS ten_bang, COUNT(*) AS so_dong 
FROM staging.collisions
UNION ALL 
SELECT 'vehicles' AS ten_bang, COUNT(*) AS so_dong 
FROM staging.vehicles
UNION ALL 
SELECT 'casualties' AS ten_bang, COUNT(*) AS so_dong 
FROM staging.casualties;