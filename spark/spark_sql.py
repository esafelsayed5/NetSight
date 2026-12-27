
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("NetSight Spark SQL") \
    .master("local[2]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

schema = """
    kpi_id INT,
    cell_id INT,
    recorded_at TIMESTAMP,
    throughput_mbps DOUBLE,
    latency_ms DOUBLE,
    dropped_calls INT,
    packet_loss DOUBLE
"""

df = spark.read.csv(
    "/NetSight/bigdata/KPIs_1000000.csv",
    header=True,
    schema=schema
)

df.createOrReplaceTempView("kpis")

print("Total KPI Records:", df.count())

cell_results = spark.sql("""
    SELECT cell_id,
           ROUND(AVG(throughput_mbps), 2) AS avg_throughput,
           ROUND(AVG(latency_ms), 2) AS avg_latency
    FROM kpis
    GROUP BY cell_id
    ORDER BY cell_id
""")

print("Average Throughput and Latency per Cell")
cell_results.show(10)

hourly_results = spark.sql("""
    SELECT cell_id,
           DATE_TRUNC('hour', recorded_at) AS hour,
           ROUND(AVG(throughput_mbps), 2) AS avg_throughput,
           ROUND(AVG(latency_ms), 2) AS avg_latency
    FROM kpis
    GROUP BY cell_id, DATE_TRUNC('hour', recorded_at)
    ORDER BY cell_id, hour
""")

print("Average Throughput and Latency per Cell and Hour")
hourly_results.show(10, truncate=False)

cell_results.write.mode("overwrite").option(
    "header", True
).csv("/NetSight/bigdata/sql_cell_results")

hourly_results.write.mode("overwrite").option(
    "header", True
).csv("/NetSight/bigdata/sql_hourly_results")

print("Spark SQL completed successfully")

spark.stop()
