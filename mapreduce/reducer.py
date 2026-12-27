
#!/usr/bin/env python3
import sys

current_cell = None
total = 0.0
count = 0

for line in sys.stdin:
    try:
        cell_id, throughput = line.strip().split("\t")
        throughput = float(throughput)
    except ValueError:
        continue

    if current_cell is not None and cell_id != current_cell:
        print(f"{current_cell}\t{total / count:.2f}")
        total = 0.0
        count = 0

    current_cell = cell_id
    total += throughput
    count += 1

if current_cell is not None:
    print(f"{current_cell}\t{total / count:.2f}")
