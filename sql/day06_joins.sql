
-- DAY 6: SQL JOINS
-- Project: TransitPulse - The Waiting Game

-- 1. INNER JOIN: Match bus arrivals with route names

SELECT
    bus_arrivals.bus_id,
    routes.route_name
FROM bus_arrivals
INNER JOIN routes
    ON bus_arrivals.route_id = routes.route_id;


-- 2. INNER JOIN: Match arrivals with routes and stops

SELECT
    bus_arrivals.bus_id,
    routes.route_name,
    stops.stop_name,
    bus_arrivals.scheduled_time,
    bus_arrivals.actual_time
FROM bus_arrivals
INNER JOIN routes
    ON bus_arrivals.route_id = routes.route_id
INNER JOIN stops
    ON bus_arrivals.stop_id = stops.stop_id
ORDER BY bus_arrivals.scheduled_time;


-- 3. LEFT JOIN: Show all arrivals and their stop names

SELECT
    bus_arrivals.bus_id,
    bus_arrivals.stop_id,
    stops.stop_name
FROM bus_arrivals
LEFT JOIN stops
    ON bus_arrivals.stop_id = stops.stop_id;


-- 4. LEFT JOIN: Count arrivals for every route

SELECT
    routes.route_id,
    routes.route_name,
    COUNT(bus_arrivals.arrival_id) AS arrival_count
FROM routes
LEFT JOIN bus_arrivals
    ON routes.route_id = bus_arrivals.route_id
GROUP BY
    routes.route_id,
    routes.route_name
ORDER BY routes.route_id;
