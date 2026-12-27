
import sys

totals = {}

for line in sys.stdin:
    cell_id, dropped_calls = line.strip().split("\t")
    totals[cell_id] = totals.get(cell_id, 0) + int(dropped_calls)

for cell_id in sorted(totals):
    print(f"{cell_id}\t{totals[cell_id]}")
