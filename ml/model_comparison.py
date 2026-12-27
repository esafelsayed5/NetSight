import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

base = Path(__file__).resolve().parent

mllib = pd.read_csv(base / "mllib_results.csv")
dnn = pd.read_csv(base / "dnn_results.csv")

results = pd.concat([mllib, dnn], ignore_index=True)

print("Model Performance Comparison:")
print(results.round(4).to_string(index=False))

results.to_csv(
    base / "model_comparison.csv", index=False
)

for metric in ["RMSE", "MAE", "R2"]:

    plt.figure(figsize=(8, 5))

    bars = plt.bar(
        results["Model"],
        results[metric],
        color=["steelblue", "orange"]
    )

    plt.bar_label(bars, fmt="%.4f", padding=3)
    plt.ylim(0, results[metric].max() * 1.15)
    plt.title(f"Model Comparison - {metric}")
    plt.ylabel(metric)
    plt.tight_layout()

    plt.savefig(
        base / f"comparison_{metric.lower()}.png",
        dpi=200
    )

    plt.close()

print("Best RMSE Model:", results.loc[
    results["RMSE"].idxmin(), "Model"
])

print("Best MAE Model:", results.loc[
    results["MAE"].idxmin(), "Model"
])

print("Best R2 Model:", results.loc[
    results["R2"].idxmax(), "Model"
])

print("Model Comparison completed successfully")
