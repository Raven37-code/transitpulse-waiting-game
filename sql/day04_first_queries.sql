-- TransitPulse: Day 4
-- SQL Basics: SELECT, WHERE, ORDER BY


-- Query 1: Display all bus arrivals
SELECT *
FROM bus_arrivals;


-- Query 2: Select specific columns
SELECT bus_id, scheduled_time, actual_time
FROM bus_arrivals;


-- Query 3: Find bus B103
SELECT bus_id, scheduled_time, actual_time
FROM bus_arrivals
WHERE bus_id = 'B103';


-- Query 4: Find the bus scheduled at 08:40
SELECT bus_id, scheduled_time, actual_time
FROM bus_arrivals
WHERE scheduled_time = '08:40';


-- Query 5: Sort by actual arrival time
SELECT bus_id, scheduled_time, actual_time
FROM bus_arrivals
ORDER BY actual_time ASC;


-- Query 6: Sort by latest actual arrival
SELECT bus_id, scheduled_time, actual_time
FROM bus_arrivals
ORDER BY actual_time DESC;


-- Query 7: Find buses scheduled at or after 08:30
SELECT bus_id, scheduled_time, actual_time
FROM bus_arrivals
WHERE scheduled_time >= '08:30'
ORDER BY scheduled_time DESC;