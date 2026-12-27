import pandas as pd
from scipy.stats import ttest_rel
from pathlib import Path

base = Path(__file__).resolve().parent
df = pd.read_csv(base / "cleaned_kpis.csv")

low = df[df["latency_ms"] <= 30]
high = df[df["latency_ms"] > 30]

low_avg = low.groupby("cell_id")["dropped_calls"].mean()
high_avg = high.groupby("cell_id")["dropped_calls"].mean()

paired = pd.concat(
    [low_avg, high_avg], axis=1
).dropna()

paired.columns = ["low_latency", "high_latency"]

t_stat, p_value = ttest_rel(
    paired["high_latency"],
    paired["low_latency"],
    alternative="greater"
)

decision = "Reject H0" if p_value < 0.05 else "Fail to reject H0"

results = {
    "Cells Tested": len(paired),
    "Low Latency Records": len(low),
    "High Latency Records": len(high),
    "Low Latency Average Dropped Calls": paired["low_latency"].mean(),
    "High Latency Average Dropped Calls": paired["high_latency"].mean(),
    "T Statistic": t_stat,
    "P Value": p_value,
    "Significance Level": 0.05,
    "Decision": decision
}

for key, value in results.items():
    print(f"{key}: {value}")

pd.DataFrame([results]).to_csv(
    base / "hypothesis_results.csv", index=False
)

print("\nHypothesis Testing completed successfully")
