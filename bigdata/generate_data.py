
import csv
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

num_records = int(sys.argv[1]) if len(sys.argv) > 1 else 1000000
num_cells = 100

output_dir = Path(__file__).resolve().parent
start_date = datetime(2026, 1, 1)

cities = ["Cairo", "Giza", "Alexandria", "Mansoura", "Tanta"]
cells = {}

with open(output_dir / "Cells_big.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["cell_id", "cell_name", "location",
                     "technology", "status"])

    for cell_id in range(1, num_cells + 1):
        technology = random.choice(["4G", "5G"])
        cells[cell_id] = technology

        writer.writerow([
            cell_id,
            f"Cell_{cell_id}",
            random.choice(cities),
            technology,
            "Active"
        ])

filename = output_dir / f"KPIs_{num_records}.csv"

with open(filename, "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "kpi_id", "cell_id", "recorded_at",
        "throughput_mbps", "latency_ms",
        "dropped_calls", "packet_loss"
    ])

    for i in range(num_records):
        cell_id = i % num_cells + 1
        timestamp = start_date + timedelta(minutes=5 * (i // num_cells))

        congestion = random.random()
        anomaly = random.random() < 0.05

        if anomaly:
            congestion += 0.8

        base_speed = 150 if cells[cell_id] == "5G" else 90

        throughput = max(5, base_speed - 65 * congestion
                         + random.gauss(0, 8))

        latency = max(5, 10 + 35 * congestion
                      + random.gauss(0, 3))

        packet_loss = max(0, 2 * congestion
                          + random.gauss(0, 0.2))

        dropped_calls = max(0, round(5 * congestion
                                     + random.gauss(0, 1)))

        writer.writerow([
            i + 1,
            cell_id,
            timestamp,
            round(throughput, 2),
            round(latency, 2),
            dropped_calls,
            round(packet_loss, 2)
        ])

print(f"Generated {num_cells} cells")
print(f"Generated {num_records} KPI records")
print(f"Dataset saved to: {filename}")
