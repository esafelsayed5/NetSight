# NetSight - Software Requirements Specification

## 1. Introduction

NetSight is a network performance monitoring dashboard
designed to analyze 4G and 5G cellular network performance.

The system integrates relational databases, big data analytics,
machine learning and AI-assisted ticket analysis.

## 2. Problem Statement

Telecommunication networks generate large amounts of data.
High latency, packet loss, dropped calls and low throughput
can negatively affect Quality of Service (QoS).

Network engineers need a centralized system to monitor
performance and identify network problems.

## 3. Project Objectives

- Monitor cellular network performance.
- Identify poorly performing network cells.
- Analyze network KPIs.
- Assist with support ticket troubleshooting.
- Process large-scale network datasets.
- Predict network throughput.
- Automate testing and software delivery.

## 4. Stakeholders

| Stakeholder | Responsibility |
|---|---|
| Network Engineer | Monitor network KPIs and investigate faults |
| Network Administrator | Monitor cell status and outages |
| Support Engineer | Analyze customer support tickets |
| Data Analyst | Analyze trends and network performance |
| Management | Review network performance reports |
| Development Team | Develop, test and maintain the system |

## 5. Requirements Elicitation

The requirements were derived using the following methods.

### Document Analysis

The Software Engineering and Big Data project specifications
were reviewed to identify the required system features.

### Data Analysis

The network database structure and available KPI measurements
were examined to identify monitoring requirements.

### Scenario Analysis

Typical network monitoring scenarios were considered,
including poor connectivity, high latency, dropped calls
and customer support complaints.

### Prototyping

The Streamlit dashboard was developed incrementally
to demonstrate and validate system functionality.

## 6. Functional Requirements

| ID | Requirement |
|---|---|
| FR01 | Store network cells, users, KPIs, outages and tickets |
| FR02 | Display total and active network cells |
| FR03 | Display user, outage and ticket counts |
| FR04 | Calculate average network performance metrics |
| FR05 | Classify network cells as Good or Poor |
| FR06 | Display alerts for poorly performing cells |
| FR07 | Generate network performance reports in CSV format |
| FR08 | Display support ticket information |
| FR09 | Analyze tickets using the GPT API when available |
| FR10 | Provide an offline ticket demonstration |
| FR11 | Store large datasets using Hadoop HDFS |
| FR12 | Calculate dropped calls using MapReduce and Spark |
| FR13 | Analyze network performance using Spark SQL |
| FR14 | Compare CSV and Parquet performance |
| FR15 | Store and analyze KPI documents using MongoDB |
| FR16 | Perform statistical hypothesis testing |
| FR17 | Visualize network performance data |
| FR18 | Predict throughput using Random Forest and DNN |
| FR19 | Compare machine learning model performance |
| FR20 | Display saved analytics results through Streamlit |

## 7. Non-Functional Requirements

| ID | Attribute | Requirement |
|---|---|---|
| NFR01 | Performance | Average local HTTP response time below 1 second under the defined JMeter workload |
| NFR02 | Reliability | Handle API failures without crashing the dashboard |
| NFR03 | Security | Keep API credentials outside source control and Docker images |
| NFR04 | Scalability | Support batch analysis of one million KPI records |
| NFR05 | Usability | Provide clear navigation and readable visualizations |
| NFR06 | Maintainability | Organize source code into separate modules |
| NFR07 | Portability | Support dashboard execution using Docker |
| NFR08 | Testability | Support automated unit, integration and system testing |
| NFR09 | Availability | Provide container health checks and offline ticket demonstration |
| NFR10 | Monitoring | Provide container logs and resource usage information |
| NFR11 | Automation | Automatically build and test changes using GitHub Actions |
| NFR12 | Fault Tolerance | Configure API timeout protection at 30 seconds |

## 8. Business Rules

A network cell is classified as Poor when at least
one of the following conditions is satisfied.

- Average latency exceeds 30 ms.
- Average packet loss exceeds 1%.
- Average throughput is below 50 Mbps.

Otherwise, the network cell is classified as Good.

These thresholds are project-specific monitoring rules.

## 9. System Constraints

- The project uses simulated network measurements.
- Hadoop operates on a single DataNode.
- Live GPT analysis requires valid API credentials and credits.
- The dashboard displays previously generated big data results.
- The Docker container runs the dashboard and saved results.
- The system does not control physical network infrastructure.

## 10. Acceptance Criteria

| ID | Acceptance Criteria |
|---|---|
| AC01 | Dashboard displays five network cells and four active cells |
| AC02 | Cell_C is identified as having poor performance |
| AC03 | All eight dashboard pages load successfully |
| AC04 | Ticket assistant handles missing API credentials safely |
| AC05 | Hadoop and Spark produce identical dropped-call totals |
| AC06 | Both prediction models are evaluated on the same test dataset |
| AC07 | Docker container reports a healthy status |
| AC08 | Automated tests complete without failures |
| AC09 | GitHub Actions successfully builds and tests the application |
| AC10 | Docker image is delivered as a GitHub artifact on successful main pushes |
| AC11 | Live GPT analysis returns a summary and troubleshooting suggestions when credits are available |

## 11. Validation Status

Automated testing, local performance testing and Docker
deployment have been completed successfully.

Live GPT response validation remains pending API credits.
