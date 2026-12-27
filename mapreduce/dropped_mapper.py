
import sys
import csv

for row in csv.reader(sys.stdin):
    if not row or row[0] == "kpi_id":
        continue

    try:
        cell_id = row[1]
        dropped_calls = int(row[5])
        print(f"{cell_id}\t{dropped_calls}")
    except (ValueError, IndexError):
        continue
