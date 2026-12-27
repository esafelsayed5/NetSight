-- NetSight Network Performance Dashboard
-- Group 11 - Software Engineering
-- SQL Queries

-- 1. SELECT: Display all network cells
SELECT * FROM Cells;

-- 2. WHERE: Display active cells
SELECT cell_name, location, technology
FROM Cells
WHERE LOWER(status) = 'active';

-- 3. SUM: Calculate total dropped calls
SELECT SUM(dropped_calls) AS total_dropped_calls
FROM KPIs;

-- 4. AVG: Calculate average network performance
SELECT
    ROUND(AVG(throughput_mbps), 2) AS avg_throughput,
    ROUND(AVG(latency_ms), 2) AS avg_latency,
    ROUND(AVG(packet_loss), 2) AS avg_packet_loss
FROM KPIs;

-- 5. COUNT: Count all network tickets
SELECT COUNT(*) AS total_tickets
FROM Tickets;

-- 6. INNER JOIN: Display cells with KPI measurements
SELECT
    c.cell_name,
    c.location,
    k.throughput_mbps,
    k.latency_ms,
    k.dropped_calls
FROM Cells c
INNER JOIN KPIs k
ON c.cell_id = k.cell_id;

-- 7. LEFT JOIN: Display all cells including cells without outages
SELECT
    c.cell_name,
    c.location,
    o.cause,
    o.status
FROM Cells c
LEFT JOIN Outages o
ON c.cell_id = o.cell_id;

-- 8. RIGHT JOIN: Display all users including users without tickets
SELECT
    u.username,
    u.region,
    t.title,
    t.priority,
    t.status
FROM Tickets t
RIGHT JOIN Users u
ON t.user_id = u.user_id;

-- 9. GROUP BY: Calculate performance per cell
SELECT
    c.cell_name,
    ROUND(AVG(k.throughput_mbps), 2) AS avg_throughput,
    ROUND(AVG(k.latency_ms), 2) AS avg_latency,
    SUM(k.dropped_calls) AS total_dropped_calls
FROM Cells c
INNER JOIN KPIs k
ON c.cell_id = k.cell_id
GROUP BY c.cell_id, c.cell_name;

-- 10. HAVING: Identify low-performance cells
SELECT
    c.cell_name,
    ROUND(AVG(k.throughput_mbps), 2) AS avg_throughput
FROM Cells c
INNER JOIN KPIs k
ON c.cell_id = k.cell_id
GROUP BY c.cell_id, c.cell_name
HAVING AVG(k.throughput_mbps) < 50;
