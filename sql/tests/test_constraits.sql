-- Create temp table
CREATE TEMPORARY TABLE test_collisions (
    collision_index     TEXT        PRIMARY KEY,
    collision_year      SMALLINT    NOT NULL,
    number_of_vehicles  INTEGER     NOT NULL    CHECK(number_of_vehicles >= 1)
);

CREATE TEMPORARY TABLE test_vehicles (
    collision_index     TEXT        
        REFERENCES test_collisions(collision_index) 
        ON DELETE CASCADE   ON UPDATE CASCADE,
    vehicle_reference   INTEGER     CHECK(vehicle_reference >= 1),
    PRIMARY KEY(collision_index, vehicle_reference)
);

CREATE TEMPORARY TABLE test_casualties (
    collision_index     TEXT        NOT NULL,
    casualty_reference  INTEGER     NOT NULL    CHECK(casualty_reference >= 1),
    vehicle_reference   INTEGER     NOT NULL,
    casualty_severity   SMALLINT    NOT NULL    CHECK(casualty_severity IN (1, 2, 3)),
    PRIMARY KEY(collision_index, casualty_reference),
    FOREIGN KEY(collision_index, vehicle_reference) 
        REFERENCES test_vehicles(collision_index, vehicle_reference) 
        ON DELETE CASCADE 
        ON UPDATE CASCADE
);

-- Insert valid data
INSERT INTO test_collisions (collision_index, collision_year, number_of_vehicles)
VALUES
    ('A01', 2025, 2);

INSERT INTO test_vehicles (collision_index, vehicle_reference)
VALUES
    ('A01', 1),
    ('A01', 2);

INSERT INTO test_casualties (collision_index, casualty_reference, vehicle_reference, casualty_severity)
VALUES
    ('A01', 1, 1, 1),
    ('A01', 2, 1, 2),
    ('A01', 3, 2, 3);

-- Verify sample data
SELECT
    'collisions' AS table_names,
    COUNT(*) AS total_rows
FROM
    test_collisions
UNION ALL
SELECT
    'vehicles' AS table_names,
    COUNT(*) AS total_rows
FROM
    test_vehicles
UNION ALL
SELECT
    'casualties' AS table_names,
    COUNT(*) AS total_rows
FROM
    test_casualties;

-- Test case
-- TC01. Duplicate primary key in Collisions
DO $$
BEGIN
    INSERT INTO test_collisions
    VALUES ('A01', 2025, 3);

    RAISE EXCEPTION 'TC01 - FAILED: duplicate PK accepted';

EXCEPTION
    WHEN unique_violation THEN
        RAISE NOTICE 'TC01 - PASSED';
END;
$$;

-- TC02. Insert collision_year = NULL into collisions
DO $$
BEGIN
    INSERT INTO test_collisions
    VALUES ('A02', NULL, 3);

    RAISE EXCEPTION 'TC02 - FAILED: null accepted';

EXCEPTION
    WHEN not_null_violation THEN
        RAISE NOTICE 'TC02 - PASSED';
END;
$$;

-- TC03. Insert number_of_vehicles = -1 into collisions
DO $$
BEGIN
    INSERT INTO test_collisions
    VALUES ('A03', 2025, -1);

    RAISE EXCEPTION 'TC03 - FAILED: invalid vehicle count accepted accepted';

EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'TC03 - PASSED';
END;
$$;

-- T04. Insert invalid Foreign Key - Vehicles -> Collisions
DO $$
BEGIN
    INSERT INTO test_vehicles
    VALUES ('A02', 1);

    RAISE EXCEPTION 'TC04 - FAILED: invalid FK accepted';

EXCEPTION
    WHEN foreign_key_violation THEN
        RAISE NOTICE 'TC04 - PASSED';
END;
$$;

-- TC05. Duplicate primary key in Vehicles
DO $$
BEGIN
    INSERT INTO test_vehicles
    VALUES ('A01', 1);

    RAISE EXCEPTION 'TC05 - FAILED: duplicate PK accepted';

EXCEPTION
    WHEN unique_violation THEN
        RAISE NOTICE 'TC05 - PASSED';
END;
$$;

-- T06. Insert invalid Foreign Key - Casualties -> Vehicles
DO $$
BEGIN
    INSERT INTO test_casualties
    VALUES ('A01', 4, 3, 1);

    RAISE EXCEPTION 'TC06 - FAILED: invalid FK accepted';

EXCEPTION
    WHEN foreign_key_violation THEN
        RAISE NOTICE 'TC06 - PASSED';
END;
$$;

-- TC07. Insert casualty_severity = 5 into Casualties
DO $$
BEGIN
    INSERT INTO test_casualties
    VALUES ('A01', 4, 1, 5);

    RAISE EXCEPTION 'TC07 - FAILED: invalid casualty_severity accepted';

EXCEPTION
    WHEN check_violation THEN
        RAISE NOTICE 'TC07 - PASSED';
END;
$$;

-- TC08. Insert same vehicle_reference in different collision
DO $$
BEGIN
    INSERT INTO test_collisions
    VALUES ('A02', 2025, 1);

    INSERT INTO test_vehicles
    VALUES ('A02', 1);

      RAISE NOTICE 'TC08 - PASSED';

EXCEPTION
    WHEN unique_violation THEN
        RAISE EXCEPTION 'TC08 - FAILED: valid composite PK rejected';
END;
$$;
