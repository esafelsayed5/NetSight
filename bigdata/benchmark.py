
import subprocess
import time
import csv
import statistics
from pathlib import Path
from uuid import uuid4

base = Path.home() / "NetSight"
sizes = [10000, 100000, 1000000]
repeats = 3

jar = "/opt/hadoop/share/hadoop/tools/lib/hadoop-streaming-3.4.1.jar"

mapper = base / "mapreduce/dropped_mapper.py"
reducer = base / "mapreduce/dropped_reducer.py"
spark_script = base / "spark/dropped_calls_rdd.py"

fs = subprocess.check_output(
    ["hdfs", "getconf", "-confKey", "fs.defaultFS"],
    text=True
).strip()

run_id = uuid4().hex[:8]
results = []

def run_job(command):
    start = time.perf_counter()
    subprocess.run(command, check=True)
    return time.perf_counter() - start

for size in sizes:
    hadoop_times = []
    spark_times = []

    input_path = f"/NetSight/bigdata/KPIs_{size}.csv"

    for run in range(1, repeats + 1):
        hadoop_output = f"/NetSight/bigdata/bench_{run_id}_hadoop_{size}_{run}"
        spark_output = f"/NetSight/bigdata/bench_{run_id}_spark_{size}_{run}"

        hadoop_command = [
            "hadoop", "jar", jar,
            "-files", f"{mapper},{reducer}",
            "-mapper", "python3 dropped_mapper.py",
            "-reducer", "python3 dropped_reducer.py",
            "-input", input_path,
            "-output", hadoop_output
        ]

        spark_command = [
            "spark-submit",
            "--conf", f"spark.hadoop.fs.defaultFS={fs}",
            str(spark_script),
            input_path,
            spark_output
        ]

        hadoop_time = run_job(hadoop_command)
        spark_time = run_job(spark_command)

        hadoop_times.append(hadoop_time)
        spark_times.append(spark_time)

        print(f"{size} records - Run {run}")
        print(f"Hadoop: {hadoop_time:.3f} seconds")
        print(f"Spark: {spark_time:.3f} seconds")

        results.append([
            size, run,
            round(hadoop_time, 3),
            round(spark_time, 3)
        ])

    print(f"Hadoop Average: {statistics.mean(hadoop_times):.3f}")
    print(f"Spark Average: {statistics.mean(spark_times):.3f}")

output = base / "bigdata/benchmark_results.csv"

with open(output, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "records", "run",
        "hadoop_seconds", "spark_seconds"
    ])
    writer.writerows(results)

print("Benchmark completed successfully")
print(f"Results saved to: {output}")
