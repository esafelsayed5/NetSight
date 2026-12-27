
# MongoDB vs SQLite Comparison

## Overview

NetSight uses SQLite as a relational database and MongoDB as a NoSQL database for network KPI analysis.

## Database Design Comparison

| Feature | SQLite | MongoDB |
|---|---|---|
| Database Type | Relational | NoSQL |
| Data Storage | Tables and rows | BSON documents |
| Schema | Fixed schema | Flexible schema |
| Relationships | Primary and foreign keys | References and nested documents |
| Query Language | SQL | MongoDB Query Language |
| Aggregation | GROUP BY, AVG, SUM | $group, $avg, $sum |
| Scalability | Mainly vertical | Supports horizontal scaling |
| Data Structure | Structured | Semi-structured |

## SQLite Design

The original NetSight database contains five tables:

- Cells
- Users
- KPIs
- Outages
- Tickets

SQLite uses relationships between tables to maintain data consistency.

## MongoDB Design

MongoDB stores 1,000,000 simulated KPI records in the kpi_logs collection.

Each document contains:

- KPI ID
- Cell ID
- Timestamp
- Nested performance metrics
- Nested call statistics

Indexes are created for cell_id and recorded_at.

## Advantages and Disadvantages

### SQLite

Advantages:
- Simple to use.
- Supports relational integrity.
- Suitable for structured application data.

Disadvantages:
- Less flexible schema.
- Limited horizontal scalability.

### MongoDB

Advantages:
- Flexible document structure.
- Supports nested data.
- Supports horizontal scaling through sharding.
- Suitable for semi-structured network logs.

Disadvantages:
- Relationships are less straightforward.
- Requires additional database server resources.

## Results Verification

- Total KPI documents: 1,000,000
- Total cells: 100
- Total dropped calls: 2,742,637
- Hadoop and MongoDB results: Match
- Spark SQL and MongoDB throughput: Match
- Spark SQL and MongoDB latency: Match

## Conclusion

SQLite is suitable for managing the original NetSight application data.

MongoDB is suitable for storing and analyzing large volumes of semi-structured KPI logs.

The comparison focuses on database design rather than execution speed because the original SQLite database uses a smaller dataset.

MongoDB was tested locally on a single machine, not a distributed cluster.
