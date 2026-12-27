
# NetSight - Network Monitoring Dashboard

## Project Overview

NetSight is a simple network monitoring project that helps analyze cellular network performance using Python, SQLite, Pandas, and Streamlit.

The project monitors network cells, analyzes performance data, and identifies cells with poor network performance.

## Technologies Used

- Python
- SQLite
- Pandas
- Streamlit
- Git and GitHub
- Ubuntu (WSL)

## Database

The project uses a SQLite database called `netsight.db`.

The database contains five tables:

1. Cells - Stores cell information, location, technology, and status.
2. Users - Stores user information.
3. KPIs - Stores network performance measurements.
4. Outages - Stores network outage information.
5. Tickets - Stores support ticket information.

## Data Analysis

Pandas is used to analyze the network data.

The analysis includes:

- Average throughput for each cell.
- Average latency for each cell.
- Average packet loss for each cell.
- Identification of cells with poor network performance.
- Exporting network performance reports to CSV.

## Network Health Monitoring

The system classifies network cells as Good or Poor.

A cell is classified as Poor if:

- Average latency is greater than 30 ms.
- Average packet loss is greater than 1.
- Average throughput is less than 50 Mbps.

Otherwise, the cell is classified as Good.

## Streamlit Dashboard

The Streamlit dashboard displays:

- Total number of cells.
- Number of active cells.
- Total support tickets.
- Network performance tables.
- Average throughput and latency charts.
- Network health status.
- Network health summary.
- Alerts for cells with poor performance.

## Results

The database contains 5 network cells.

- Total Cells: 5
- Active Cells: 4
- Total Tickets: 5
- Good Performance: 4 cells
- Poor Performance: 1 cell

Cell_C was identified as having poor network performance because of high latency, high packet loss, and low throughput.

## Project Files

- `netsight.db` - SQLite database.
- `dashboard.py` - Streamlit dashboard.
- `Cells.csv` - Cell information.
- `Users.csv` - User information.
- `KPIs.csv` - Network performance data.
- `Outages.csv` - Outage information.
- `Tickets.csv` - Support tickets.
- `network_report.csv` - Network analysis report.

## How to Run

1. Open Ubuntu (WSL).
2. Navigate to the project folder:

```bash
cd ~/NetSight
```

3. Activate the virtual environment:

```bash
source venv/bin/activate
```

4. Install the required libraries if needed:

```bash
pip install pandas streamlit
```

5. Start the dashboard:

```bash
streamlit run dashboard.py
```

6. Open the dashboard in your browser:

http://localhost:8501

## Conclusion

NetSight demonstrates how Python, SQLite, Pandas, and Streamlit can be used together to monitor network performance, analyze cellular network data, and identify network problems using a simple interactive dashboard.

## Hadoop HDFS Integration

NetSight uses Apache Hadoop 3.4.1 to store and process network monitoring data.

The five CSV datasets are uploaded to Hadoop Distributed File System (HDFS):

- Cells.csv
- Users.csv
- KPIs.csv
- Outages.csv
- Tickets.csv

HDFS directory: `/NetSight/`

## Hadoop MapReduce Analysis

NetSight uses Hadoop Streaming with Python Mapper and Reducer scripts to calculate the average network throughput for each cell.

The Mapper reads `KPIs.csv` and extracts cell IDs and throughput values.

The Reducer groups records by cell ID and calculates the average throughput.

### MapReduce Results

| Cell | Average Throughput (Mbps) |
|---|---:|
| Cell_A | 81.85 |
| Cell_B | 115.40 |
| Cell_C | 35.20 |
| Cell_D | 95.00 |
| Cell_E | 88.40 |

The results are stored in HDFS at `/NetSight/throughput_results/` and exported locally to `mapreduce/throughput_results.txt`.

## Dashboard Integration

The Streamlit dashboard displays Hadoop MapReduce results in a table and bar chart, allowing users to compare network throughput across all five cells.

The dashboard successfully integrates SQLite, Pandas, Hadoop HDFS, and Hadoop MapReduce.
