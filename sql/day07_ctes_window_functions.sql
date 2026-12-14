
-- DAY 7: CTEs AND WINDOW FUNCTIONS
-- Project: TransitPulse - The Waiting Game

-- 1. CTE: Find buses delayed by 10 minutes or more

WITH bus_delays AS (
    SELECT
        bus_id,
        route_id,
        EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60
            AS delay_minutes
    FROM bus_arrivals
)
SELECT *
FROM bus_delays
WHERE delay_minutes >= 10
ORDER BY delay_minutes DESC;


-- 2. Window Function: Rank buses by delay

SELECT
    bus_id,
    route_id,
    EXTRACT(EPOCH FROM (actual_time - scheduled_time)) / 60
        AS delay_minutes,
    RANK() OVER (
        ORDER BY actual_time - scheduled_time DESC
    ) AS delay_rank
FROM bus_arrivals;
