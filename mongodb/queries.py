
from pymongo import MongoClient
import csv
from pathlib import Path

client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["netsight"]
collection = db["kpi_logs"]

print("Total Documents:", collection.count_documents({}))

print("\nHigh Latency Records:")
for doc in collection.find(
    {"performance.latency_ms": {"$gt": 30}}
).limit(5):
    print(doc)

print("\nHigh Packet Loss Records:")
for doc in collection.find(
    {"performance.packet_loss": {"$gt": 1}}
).limit(5):
    print(doc)

pipeline = [
    {
        "$group": {
            "_id": "$cell_id",
            "avg_throughput": {
                "$avg": "$performance.throughput_mbps"
            },
            "avg_latency": {
                "$avg": "$performance.latency_ms"
            },
            "total_dropped_calls": {
                "$sum": "$calls.dropped_calls"
            }
        }
    },
    {"$sort": {"_id": 1}}
]

results = list(collection.aggregate(pipeline))

print("\nPerformance per Cell:")
for row in results[:10]:
    print(row)

print("\nWorst 10 Cells by Dropped Calls:")

worst_cells = sorted(
    results,
    key=lambda x: x["total_dropped_calls"],
    reverse=True
)[:10]

for row in worst_cells:
    print(row)

hourly_pipeline = [
    {
        "$group": {
            "_id": {
                "cell_id": "$cell_id",
                "hour": {
                    "$dateTrunc": {
                        "date": "$recorded_at",
                        "unit": "hour"
                    }
                }
            },
            "avg_throughput": {
                "$avg": "$performance.throughput_mbps"
            },
            "avg_latency": {
                "$avg": "$performance.latency_ms"
            }
        }
    },
    {"$sort": {"_id.cell_id": 1, "_id.hour": 1}}
]

print("\nHourly Performance:")
for row in collection.aggregate(
    hourly_pipeline + [{"$limit": 10}],
    allowDiskUse=True
):
    print(row)

output = Path.home() / "NetSight/mongodb/cell_results.csv"

with open(output, "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "cell_id",
        "avg_throughput",
        "avg_latency",
        "total_dropped_calls"
    ])

    for row in results:
        writer.writerow([
            row["_id"],
            round(row["avg_throughput"], 2),
            round(row["avg_latency"], 2),
            row["total_dropped_calls"]
        ])

print("\nMongoDB Queries completed successfully")
print("Results saved to:", output)

client.close()
