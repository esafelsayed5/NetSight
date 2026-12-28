
# NetSight - Telecom Network Monitoring and Big Data Analytics

## Academic Project

- Theme 9 - 5G/6G Network QoS Monitoring
- Software Engineering - CCAS 4.3
- Big Data - CCAS 5.18
- Group 11

## Team Members

| Name | Student ID |
|---|---|
| Abdelhamid Yasser | 202200681 |
| Esaf Tarek | 202201782 |
| Ezat Ezat | 202102709 |

## Project Overview

NetSight is an integrated telecom network monitoring
and big data analytics platform.

The system combines network performance monitoring,
database management, AI-assisted ticket analysis,
distributed data processing and machine learning.

The project analyzes one million simulated 4G and 5G
network measurements across 100 network cells.

## Key Features

- Interactive network monitoring dashboard
- Network health classification and alerts
- AI-assisted support ticket analysis
- Distributed big data processing
- Statistical analysis and hypothesis testing
- Machine learning and deep learning
- Automated software testing
- Docker containerization
- Continuous integration and delivery
- Security checks and recovery testing

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Dashboard | Streamlit |
| Databases | SQLite, MongoDB |
| Big Data | Hadoop, HDFS, MapReduce, Spark |
| Data Analysis | Pandas, NumPy, SciPy |
| Visualization | Matplotlib, Streamlit |
| Machine Learning | Spark MLlib |
| Deep Learning | TensorFlow, Keras |
| Generative AI | OpenAI API |
| Testing | unittest, Selenium, Apache JMeter |
| DevOps | Docker, GitHub Actions |
| Version Control | Git, GitHub |
| Environment | Ubuntu 22.04, WSL 2 |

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
python -m pip install -r requirements-dashboard.txt
```

5. Start the dashboard:

```bash
streamlit run dashboard.py
```

6. Open the dashboard in your browser:

http://localhost:8501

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


## Software Testing and Quality Assurance

The project includes automated testing, manual acceptance
testing, performance evaluation and security validation.

### Automated Testing Results

| Testing Type | Tool | Passed |
|---|---|---:|
| Unit Testing | unittest | 4/4 |
| Integration Testing | unittest | 6/6 |
| System Testing | Streamlit AppTest | 11/11 |
| Browser Testing | Selenium | 10/10 |
| API Security Testing | unittest | 1/1 |
| Database Security Testing | unittest | 4/4 |
| Timeout Testing | unittest | 1/1 |
| **Total** | | **37/37** |

- Automated test success rate of 100%.
- Execution time of 18.316 seconds.
- All 9 manual acceptance tests passed.

### Performance Testing

Apache JMeter was used to measure local HTTP performance.

| Metric | Result |
|---|---:|
| Virtual Users | 5 |
| Total Requests | 50 |
| Successful Requests | 50 |
| Error Rate | 0% |
| Average Response Time | 2.3 ms |
| Maximum Response Time | 29 ms |
| 95th Percentile | 4 ms |

These measurements cover local HTTP requests.
Full browser rendering and production-scale traffic
were outside the test scope.

### Security Controls

- Read-only SQLite dashboard connections.
- API credentials stored in environment variables.
- Sensitive files excluded from Git and Docker builds.
- API timeout configured at 30 seconds.
- Controlled API exception handling.
- Non-root Docker execution.
- Localhost-only container port binding.

### Database Security Validation

| Operation | Expected Behavior | Result |
|---|---|---|
| SELECT | Allowed | Passed |
| INSERT | Blocked | Passed |
| UPDATE | Blocked | Passed |
| DELETE | Blocked | Passed |

### Availability and Recovery

Docker automatic recovery was tested by terminating
the main application process inside the container.

| Metric | Result |
|---|---|
| Restart Policy | unless-stopped |
| Initial Restart Count | 0 |
| Final Restart Count | 1 |
| Container Status | Running |
| Health Status | Healthy |
| HTTP Health Response | OK |

The application was healthy when checked after 45 seconds.

### Testing Documentation

- [Automated Test Results](tests/test_results.txt)
- [Testing Source Code](tests/)
- [JMeter Test Plan](tests/performance_test.jmx)
- [Performance Statistics](tests/performance_report/statistics.json)
- [Software Quality Assurance Plan](docs/sqa_plan.md)

## Docker Deployment

NetSight supports containerized deployment using Docker.

The Docker image includes the Streamlit dashboard,
SQLite database and previously generated analytics results.

### Build the Docker Image

```bash
docker build -t netsight-dashboard:1.1 .
```

### Run the Container

```bash
docker run -d --name netsight-secure \
--restart unless-stopped \
-p 127.0.0.1:18503:8501 \
netsight-dashboard:1.1
```

Open the dashboard at http://localhost:18503

### Docker Configuration

| Configuration | Value |
|---|---|
| Base Image | Python 3.10 Slim |
| Container Port | 8501 |
| Host Port | 18503 |
| Execution User | Non-root |
| Health Check Interval | 30 seconds |
| Restart Policy | unless-stopped |

### Monitoring and Logging

```bash
docker ps
docker stats netsight-secure --no-stream
docker logs netsight-secure
```

## Continuous Integration and Delivery

GitHub Actions automates application building,
testing and Docker image delivery.

### Pipeline Stages

1. Checkout repository.
2. Configure Python environment.
3. Install dependencies.
4. Build Docker image.
5. Start Docker container.
6. Verify container health.
7. Execute automated tests.
8. Monitor container resources.
9. Collect application logs.
10. Upload test results.
11. Deliver Docker image on successful main pushes.
12. Clean up the container.

### Recorded Pipeline Results

| Workflow | Duration | Status |
|---|---|---|
| Docker Feature Branch | 2m 34s | Passed |
| Docker Pull Request | 2m 37s | Passed |
| Main Branch Merge | 2m 48s | Passed |

### Delivered Artifacts

| Artifact | Recorded Size |
|---|---:|
| Docker Image | 173 MB |
| Test Results | 777 Bytes |

### DevOps Files

- [Dockerfile](Dockerfile)
- [Docker Ignore](.dockerignore)
- [Dashboard Dependencies](requirements-dashboard.txt)
- [CI/CD Workflow](.github/workflows/ci-cd.yml)
- [GitHub Actions](https://github.com/esafelsayed5/NetSight/actions)


## GPT Ticket Assistant

NetSight integrates the OpenAI API to assist
support engineers with network fault tickets.

### Features

- Ticket summarization.
- Possible technical cause identification.
- Three safe troubleshooting steps.
- Structured responses in simple English.
- Offline demonstration mode.
- API exception and timeout handling.

### Configuration

| Parameter | Value |
|---|---|
| Model | gpt-5.4-mini |
| API | OpenAI Responses API |
| Input Format | JSON |
| Maximum Output Tokens | 400 |
| Timeout | 30 seconds |
| Automatic Retries | 0 |

### API Key Setup

For live GPT functionality during local execution,
create a private `.env` file in the project root.

```text
OPENAI_API_KEY=your_api_key_here
```

Never commit real API credentials to GitHub.

The offline demonstration is available without API credits.

Live GPT response quality evaluation remains pending
because sufficient API credits were unavailable.

## Final Project Reports

| Report | Download |
|---|---|
| Software Engineering Final Report | [PDF](reports/NetSight_Software_Engineering_Report.pdf) |
| Big Data Final Report | [PDF](reports/NetSight_Big_Data_Report.pdf) |
| Testing, Security and SQA Report | [PDF](reports/NetSight_Testing_Security_SQA.pdf) |

## Project Documentation

### Software Engineering

- [Software Requirements Specification](docs/requirements.md)
- [Agile and Scrum Plan](docs/agile_scrum.md)
- [Software Quality Assurance Plan](docs/sqa_plan.md)
- [GPT Prompt Engineering and Evaluation](docs/prompt_engineering.md)

### System Design

- [Entity Relationship Diagram](docs/erd.png)
- [System Architecture](docs/architecture.png)
- [UML Use Case Diagram](docs/use_case.png)

### Entity Relationship Diagram

![ERD](docs/erd.png)

### UML Use Case Diagram

![Use Case Diagram](docs/use_case.png)

## Running Automated Tests

Start the Streamlit dashboard on port 8501.

Install the additional test dependencies.

```bash
python -m pip install selenium==4.55.0 pysqlite3-binary
```

Run the automated test suite.

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Run Selenium tests against the Docker deployment.

```bash
BASE_URL=http://localhost:18503 python -m unittest discover -s tests -p "test_selenium.py" -v
```

## Future Improvements

- Live GPT response evaluation.
- Multi-node Hadoop deployment.
- Real-time network data collection.
- Improved prediction accuracy.
- Extended security and performance testing.

## Conclusion

NetSight combines software engineering and big data
analytics to support telecom network monitoring.

The project demonstrates relational and NoSQL databases,
distributed processing, statistical analysis, machine
learning, AI-assisted ticket analysis and automated testing.

The dashboard was successfully containerized and tested
using Docker and GitHub Actions.

All 37 automated tests passed in the recorded local run.
