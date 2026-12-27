import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent
df = pd.read_csv(base.parent / "bigdata/KPIs_1000000.csv")

print("Original Records:", len(df))
print("Columns:", len(df.columns))

print("\nFirst 5 Records:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

df["recorded_at"] = pd.to_datetime(
    df["recorded_at"], errors="coerce"
)

df = df.dropna()
df = df.drop_duplicates()

df = df[
    (df["throughput_mbps"] >= 0) &
    (df["latency_ms"] >= 0) &
    (df["dropped_calls"] >= 0) &
    (df["packet_loss"].between(0, 100))
]

print("\nCleaned Records:", len(df))
print("Removed Records:", 1000000 - len(df))
print("Total Cells:", df["cell_id"].nunique())

metrics = [
    "throughput_mbps",
    "latency_ms",
    "dropped_calls",
    "packet_loss"
]

summary = df[metrics].describe()

print("\nSummary Statistics:")
print(summary.round(3))

summary.to_csv(base / "summary_statistics.csv")
df.to_csv(base / "cleaned_kpis.csv", index=False)

print("\nData Exploration completed successfully")
