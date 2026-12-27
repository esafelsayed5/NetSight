
import sys
import csv
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("NetSight Dropped Calls RDD") \
    .master("local[2]") \
    .getOrCreate()

sc = spark.sparkContext
sc.setLogLevel("ERROR")

input_path = sys.argv[1]
output_path = sys.argv[2]

data = sc.textFile(input_path)

results = data \
    .filter(lambda line: line.strip() and not line.startswith("kpi_id,")) \
    .map(lambda line: next(csv.reader([line]))) \
    .map(lambda row: (row[1], int(row[5]))) \
    .reduceByKey(lambda a, b: a + b) \
    .sortByKey(numPartitions=1)

results.map(lambda x: f"{x[0]}\t{x[1]}") \
    .saveAsTextFile(output_path)

print("Spark RDD completed successfully")

spark.stop()
