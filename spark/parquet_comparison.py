
import time
import csv
import statistics
from pathlib import Path
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("NetSight Parquet Comparison") \
    .master("local[2]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

csv_path = "/NetSight/bigdata/KPIs_1000000.csv"
parquet_path = "/NetSight/bigdata/KPIs_parquet"

schema = """
    kpi_id INT,
    cell_id INT,
    recorded_at TIMESTAMP,
    throughput_mbps DOUBLE,
    latency_ms DOUBLE,
    dropped_calls INT,
    packet_loss DOUBLE
"""

csv_df = spark.read.csv(
    csv_path, header=True, schema=schema
)

csv_df.write.mode("overwrite").parquet(parquet_path)

parquet_df = spark.read.parquet(parquet_path)

print("CSV Records:", csv_df.count())
print("Parquet Records:", parquet_df.count())

csv_df.createOrReplaceTempView("csv_kpis")
parquet_df.createOrReplaceTempView("parquet_kpis")

query = """
    SELECT cell_id,
           ROUND(AVG(throughput_mbps), 2) AS avg_throughput,
           ROUND(AVG(latency_ms), 2) AS avg_latency
    FROM {}
    GROUP BY cell_id
    ORDER BY cell_id
"""

csv_times = []
parquet_times = []

for run in range(3):
    spark.catalog.clearCache()

    start = time.perf_counter()
    csv_results = spark.sql(query.format("csv_kpis")).collect()
    csv_time = time.perf_counter() - start
    csv_times.append(csv_time)

    spark.catalog.clearCache()

    start = time.perf_counter()
    parquet_results = spark.sql(query.format("parquet_kpis")).collect()
    parquet_time = time.perf_counter() - start
    parquet_times.append(parquet_time)

    assert csv_results == parquet_results, "Results do not match"

    print(f"Run {run + 1}")
    print(f"CSV Time: {csv_time:.3f} seconds")
    print(f"Parquet Time: {parquet_time:.3f} seconds")

csv_avg = statistics.mean(csv_times)
parquet_avg = statistics.mean(parquet_times)

print(f"CSV Average: {csv_avg:.3f} seconds")
print(f"Parquet Average: {parquet_avg:.3f} seconds")
print(f"Parquet Speedup: {csv_avg / parquet_avg:.2f}x")
print("Query Results Match")

output = Path.home() / "NetSight/bigdata/parquet_comparison.csv"

with open(output, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "csv_seconds", "parquet_seconds"])

    for i in range(3):
        writer.writerow([
            i + 1,
            round(csv_times[i], 3),
            round(parquet_times[i], 3)
        ])

print("Parquet comparison completed successfully")

spark.stop()
