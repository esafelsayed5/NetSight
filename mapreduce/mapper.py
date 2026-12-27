
#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    if not row or row[0] == "kpi_id":
        continue

    try:
        cell_id = row[1]
        throughput = float(row[3])
        print(f"{cell_id}\t{throughput}")
    except (ValueError, IndexError):
        continue


