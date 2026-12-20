BEGIN;

INSERT INTO staging.collisions
    (collision_index, collision_year,
     number_of_vehicles, number_of_casualties)
VALUES
    ('TEST001', '2025', '2', '3');

INSERT INTO staging.vehicles
    (collision_index, vehicle_reference)
VALUES
    ('TEST001', '1'),
    ('TEST001', '2');

INSERT INTO staging.casualties
    (collision_index, vehicle_reference,
     casualty_reference, casualty_severity)
VALUES
    ('TEST001', '1', '1', '2'),
    ('TEST001', '1', '2', '3'),
    ('TEST001', '2', '3', '1');

SELECT 'collisions' AS table_name, COUNT(*) AS row_count
FROM staging.collisions
WHERE collision_index = 'TEST001'

UNION ALL

SELECT 'vehicles', COUNT(*)
FROM staging.vehicles
WHERE collision_index = 'TEST001'

UNION ALL

SELECT 'casualties', COUNT(*)
FROM staging.casualties
WHERE collision_index = 'TEST001';

ROLLBACK;
