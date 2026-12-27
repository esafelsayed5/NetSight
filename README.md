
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

## Big Data Analytics

NetSight analyzes simulated telecom network data to monitor
network performance and identify Quality of Service (QoS) problems.

### Dataset Description

The dataset contains simulated 4G and 5G network measurements
from 100 network cells across five Egyptian cities.

| Dataset | Records |
|---|---:|
| Small | 10,000 |
| Medium | 100,000 |
| Large | 1,000,000 |

Each record includes:

- KPI ID
- Cell ID
- Timestamp
- Throughput (Mbps)
- Latency (ms)
- Dropped Calls
- Packet Loss (%)

### System Architecture

![System Architecture](docs/architecture.png)

### Big Data Requirements

| Requirement | Description |
|---|---|
| Volume | 1,000,000 KPI records |
| Velocity | Simulated measurements every 5 minutes per cell |
| Variety | CSV, Parquet and MongoDB documents |
| Storage | Hadoop HDFS, SQLite and MongoDB |
| Processing | Hadoop MapReduce and Apache Spark |
| Visualization | Streamlit and Matplotlib |

### Hadoop HDFS

- Hadoop Version: 3.4.1
- Block Size: 128 MiB
- Replication Factor: 1
- HDFS Directory: /NetSight/bigdata/

A replication factor of one was used because the project
runs on a single DataNode.

### Hadoop MapReduce vs Spark RDD

Both frameworks calculate the total dropped calls per cell.

| Records | Hadoop (seconds) | Spark RDD (seconds) |
|---|---:|---:|
| 10,000 | 2.668 | 4.819 |
| 100,000 | 2.533 | 4.390 |
| 1,000,000 | 3.545 | 5.127 |

Both frameworks produced identical dropped-call totals.

Hadoop was faster in our local environment.
The measurements include application startup time.

### Spark SQL and Parquet

Spark SQL calculates average throughput and latency
by network cell and hour.

| Format | Size (bytes) | Query Time (seconds) |
|---|---:|---:|
| CSV | 49,656,737 | 0.719 |
| Parquet | 9,406,338 | 0.234 |

Parquet reduced storage size by 81.06% and achieved
approximately 3.07 times faster queries.

### MongoDB

MongoDB stores one million KPI records as nested documents.

The implemented operations include:

- Data insertion
- Index creation
- High-latency filtering
- Packet loss filtering
- Aggregation pipelines
- Performance analysis by cell
- Comparison with relational database design

[MongoDB and SQLite Comparison](mongodb/database_comparison.md)

### Data Cleaning and Exploration

The dataset was checked for missing values,
duplicate records and invalid measurements.

| Metric | Result |
|---|---:|
| Total Records | 1,000,000 |
| Network Cells | 100 |
| Average Throughput | 83.331 Mbps |
| Average Latency | 28.896 ms |
| Average Packet Loss | 1.085% |
| Total Dropped Calls | 2,742,637 |

### Data Visualization

#### Throughput Distribution

![Throughput](analytics/throughput_distribution.png)

#### Latency Distribution

![Latency](analytics/latency_distribution.png)

#### Correlation Heatmap

![Correlation](analytics/correlation_heatmap.png)

### Hypothesis Testing

The hypothesis test investigates the relationship
between network latency and dropped calls.

- H0: High-latency readings do not have a higher mean dropped-call count.
- H1: High-latency readings have a higher mean dropped-call count.
- Significance level: 0.05
- Test: One-sided paired t-test across 100 cells
- T-statistic: 875.170
- P-value: 1.306e-194

The null hypothesis was rejected.

High-latency readings were associated with more dropped
calls in the simulated dataset.

### Machine Learning

Apache Spark MLlib Random Forest Regression was used
to predict network throughput.

Input features:

- Cell ID
- Latency
- Packet Loss
- Dropped Calls

Target variable:

- Throughput (Mbps)

### Deep Learning

A Deep Neural Network was implemented using TensorFlow
and Keras to predict network throughput.

- Hidden Layers: 64, 32, 16 neurons
- Activation Function: ReLU
- Optimizer: Adam
- Loss Function: Mean Squared Error
- Epochs: 20
- Batch Size: 1024

### Model Performance Comparison

Both models were evaluated using the same test dataset.

| Model | RMSE | MAE | R² |
|---|---:|---:|---:|
| Random Forest | 28.4556 | 25.7652 | 0.4222 |
| Deep Neural Network | 29.5314 | 27.1105 | 0.3777 |

Random Forest achieved lower prediction errors
and a higher R² score.

![RMSE Comparison](ml/comparison_rmse.png)

![MAE Comparison](ml/comparison_mae.png)

![R2 Comparison](ml/comparison_r2.png)

### Integrated Streamlit Dashboard

The dashboard includes eight main pages:

1. Network Overview
2. Big Data Overview
3. Hadoop & Spark
4. Spark SQL & Parquet
5. MongoDB
6. Data Analytics
7. Hypothesis Testing
8. Machine & Deep Learning

The dashboard displays SQLite data and saved analysis results.

### Project Structure

| Folder | Description |
|---|---|
| bigdata | Dataset generation and benchmarking |
| mapreduce | Hadoop Mapper and Reducer scripts |
| spark | Spark RDD, SQL and Parquet analysis |
| mongodb | MongoDB import and aggregation queries |
| analytics | Data cleaning, statistics and visualization |
| ml | Machine Learning and Deep Learning |
| docs | System architecture and documentation |

### Running the Dashboard

From the configured project environment:

```bash
cd ~/NetSight
source venv/bin/activate
streamlit run dashboard.py
```

### Limitations

- The dataset is simulated.
- Hadoop runs on a single DataNode.
- Performance results depend on local hardware.
- The dashboard uses previously generated analysis results.
- Prediction accuracy requires further improvement.

### Conclusion

NetSight combines software engineering and big data
analytics in one network monitoring dashboard.

The project demonstrates data storage, processing,
statistical analysis, visualization and throughput
prediction using one million simulated network records.

