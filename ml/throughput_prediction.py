from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import RandomForestRegressor
from pyspark.ml.evaluation import RegressionEvaluator
from pathlib import Path
import pandas as pd

base = Path(__file__).resolve().parent

spark = SparkSession.builder \
    .appName("NetSight Throughput Prediction") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

df = spark.read.csv(
    (base.parent / "analytics/cleaned_kpis.csv").as_uri(),
    header=True,
    inferSchema=True
)

features = [
    "cell_id",
    "latency_ms",
    "packet_loss",
    "dropped_calls"
]

assembler = VectorAssembler(
    inputCols=features,
    outputCol="features"
)

data = assembler.transform(df)

data = data.withColumnRenamed(
    "throughput_mbps", "label"
)

train = data.filter("kpi_id % 5 != 0")
test = data.filter("kpi_id % 5 = 0")

# Use a deterministic split that mixes cell IDs
from pyspark.sql.functions import col, xxhash64, pmod

data = data.withColumn(
    "split", pmod(xxhash64("kpi_id"), 5)
)

train = data.filter(col("split") != 0)
test = data.filter(col("split") == 0)

print("Training Records:", train.count())
print("Testing Records:", test.count())

rf = RandomForestRegressor(
    featuresCol="features",
    labelCol="label",
    numTrees=20,
    maxDepth=8,
    seed=42
)

model = rf.fit(train)

predictions = model.transform(test)

results = {"Model": "Random Forest"}

for metric in ["rmse", "mae", "r2"]:
    evaluator = RegressionEvaluator(
        labelCol="label",
        predictionCol="prediction",
        metricName=metric
    )

    value = evaluator.evaluate(predictions)
    results[metric.upper()] = value

    print(metric.upper(), ":", value)

predictions.select(
    "cell_id", "label", "prediction"
).show(10)

pd.DataFrame([results]).to_csv(
    base / "mllib_results.csv", index=False
)

model.write().overwrite().save(
    (base / "random_forest_model").as_uri()
)

test.select("kpi_id", *features, "label") \
    .write.mode("overwrite") \
    .parquet((base / "test_data").as_uri())

train.select("kpi_id", *features, "label") \
    .write.mode("overwrite") \
    .parquet((base / "train_data").as_uri())

spark.stop()

print("MLlib completed successfully")
