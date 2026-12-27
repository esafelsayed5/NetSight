
import csv
from datetime import datetime
from pathlib import Path
from pymongo import MongoClient, ReplaceOne

client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["netsight"]
collection = db["kpi_logs"]

file_path = Path.home() / "NetSight/bigdata/KPIs_1000000.csv"

batch = []
batch_size = 10000
total = 0

with open(file_path, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        document = {
            "_id": int(row["kpi_id"]),
            "cell_id": int(row["cell_id"]),
            "recorded_at": datetime.fromisoformat(row["recorded_at"]),
            "performance": {
                "throughput_mbps": float(row["throughput_mbps"]),
                "latency_ms": float(row["latency_ms"]),
                "packet_loss": float(row["packet_loss"])
            },
            "calls": {
                "dropped_calls": int(row["dropped_calls"])
            }
        }

        batch.append(
            ReplaceOne(
                {"_id": document["_id"]},
                document,
                upsert=True
            )
        )

        if len(batch) >= batch_size:
            collection.bulk_write(batch, ordered=False)
            total += len(batch)
            batch = []

            if total % 100000 == 0:
                print(f"Processed {total} records")

    if batch:
        collection.bulk_write(batch, ordered=False)
        total += len(batch)

collection.create_index("cell_id")
collection.create_index("recorded_at")

print("Total Processed Records:", total)
print("Total MongoDB Documents:", collection.count_documents({}))
print("MongoDB import completed successfully")

client.close()
