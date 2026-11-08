-- TransitPulse: Day 5
-- SQL Aggregations and Delay Analysis


-- Query 1: Count all bus arrivals
SELECT COUNT(*) AS total_arrivals
FROM bus_arrivals;


-- Query 2: Count arrivals by route
SELECT route_id, COUNT(*) AS total_arrivals
FROM bus_arrivals
GROUP BY route_id;


-- Query 3: Count arrivals by stop
SELECT stop_id, COUNT(*) AS total_arrivals
FROM bus_arrivals
GROUP BY stop_id;


-- Query 4: Calculate each bus's delay in minutes
SELECT
    bus_id,
    scheduled_time,
    actual_time,
    EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60 AS delay_minutes
FROM bus_arrivals
ORDER BY scheduled_time;


-- Query 5: Calculate overall average delay
SELECT
    ROUND(
        AVG(EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60),
        2
    ) AS average_delay_minutes
FROM bus_arrivals;


-- Query 6: Calculate average delay by route
SELECT
    route_id,
    ROUND(
        AVG(EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60),
        2
    ) AS average_delay_minutes
FROM bus_arrivals
GROUP BY route_id;


-- Query 7: Find buses delayed more than 10 minutes
SELECT
    bus_id,
    scheduled_time,
    actual_time,
    EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60 AS delay_minutes
FROM bus_arrivals
WHERE EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60 > 10
ORDER BY scheduled_time;


-- Query 8: Find buses delayed at least 5 minutes
SELECT
    bus_id,
    scheduled_time,
    actual_time,
    EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60 AS delay_minutes
FROM bus_arrivals
WHERE EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60 >= 5
ORDER BY scheduled_time;