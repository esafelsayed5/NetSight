import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

base = Path(__file__).resolve().parent
df = pd.read_csv(base / "cleaned_kpis.csv")

metrics = [
    "throughput_mbps",
    "latency_ms",
    "dropped_calls",
    "packet_loss"
]

plt.figure(figsize=(10, 6))
plt.hist(df["throughput_mbps"], bins=50)
plt.title("Throughput Distribution")
plt.xlabel("Throughput (Mbps)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(base / "throughput_distribution.png", dpi=200)
plt.close()

plt.figure(figsize=(10, 6))
plt.hist(df["latency_ms"], bins=50)
plt.title("Latency Distribution")
plt.xlabel("Latency (ms)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(base / "latency_distribution.png", dpi=200)
plt.close()

correlation = df[metrics].corr()

print("Correlation Matrix:")
print(correlation.round(3))

correlation.to_csv(base / "correlation_matrix.csv")

plt.figure(figsize=(9, 7))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".3f",
    vmin=-1,
    vmax=1
)
plt.title("KPI Correlation Matrix")
plt.tight_layout()
plt.savefig(base / "correlation_heatmap.png", dpi=200)
plt.close()

cell_avg = df.groupby("cell_id")[metrics].mean()
cell_avg.to_csv(base / "cell_statistics.csv")

plt.figure(figsize=(16, 6))
cell_avg["throughput_mbps"].plot(kind="bar")
plt.title("Average Throughput per Cell")
plt.xlabel("Cell ID")
plt.ylabel("Throughput (Mbps)")
plt.tight_layout()
plt.savefig(base / "cell_throughput.png", dpi=200)
plt.close()

plt.figure(figsize=(16, 6))
cell_avg["latency_ms"].plot(kind="bar")
plt.title("Average Latency per Cell")
plt.xlabel("Cell ID")
plt.ylabel("Latency (ms)")
plt.tight_layout()
plt.savefig(base / "cell_latency.png", dpi=200)
plt.close()

print("\nVisualization completed successfully")
print("Results saved to:", base)
