# NetSight - Agile and Scrum Plan

## 1. Project Overview

NetSight is a network monitoring and big data analytics
system developed incrementally through multiple stages.

This document organizes the project work into a Scrum-based
plan and maps completed development activities to sprint goals.

## 2. Team Members

| Name | Student ID |
|---|---|
| Abdelhamid Yasser | 202200681 |
| Esaf Tarek | 202201782 |
| Ezat Ezat | 202102709 |

## 3. Scrum Roles

| Role | Responsibility |
|---|---|
| Product Owner | Define requirements and prioritize features |
| Scrum Master | Coordinate activities and resolve obstacles |
| Developers | Implement, test and document the system |

Individual role assignments require team agreement.

## 4. Product Backlog

| ID | Feature | Priority | Status |
|---|---|---|---|
| PB01 | Database Design | High | Completed |
| PB02 | SQL Queries | High | Completed |
| PB03 | Network Dashboard | High | Completed |
| PB04 | Network Health Alerts | High | Completed |
| PB05 | Big Data Generation | High | Completed |
| PB06 | Hadoop and HDFS | High | Completed |
| PB07 | Spark Processing | High | Completed |
| PB08 | MongoDB Integration | High | Completed |
| PB09 | Statistical Analysis | High | Completed |
| PB10 | Machine Learning | High | Completed |
| PB11 | Deep Learning | High | Completed |
| PB12 | GPT Ticket Assistant | High | Implemented |
| PB13 | Live GPT Validation | High | Pending |
| PB14 | Automated Testing | High | Completed |
| PB15 | Security Validation | High | Partial |
| PB16 | Docker Deployment | High | Completed |
| PB17 | CI/CD Pipeline | High | Completed |
| PB18 | Monitoring and Logging | Medium | Completed |
| PB19 | Project Documentation | High | In Progress |
| PB20 | Presentation and Poster | High | Pending |

## 5. User Stories

| ID | User Story |
|---|---|
| US01 | As a network engineer, I want to monitor KPIs so that I can identify performance problems. |
| US02 | As an administrator, I want to view inactive cells so that I can investigate outages. |
| US03 | As a support engineer, I want to analyze tickets so that I can identify possible solutions. |
| US04 | As a data analyst, I want to process large datasets so that I can discover network trends. |
| US05 | As a manager, I want to view reports so that I can evaluate network performance. |
| US06 | As a developer, I want automated tests so that I can detect software defects. |
| US07 | As a developer, I want Docker deployment so that I can reproduce the application environment. |

## 6. Sprint Plan

The following sprint structure is a retrospective organization
of development milestones and remaining work.

### Sprint 1 - Database and Dashboard

Goal: Establish the core monitoring system.

- Database design and ERD
- SQLite implementation
- SQL queries
- CSV export
- Streamlit dashboard
- Network health classification

Status: Completed

### Sprint 2 - Big Data Processing

Goal: Process large-scale telecom datasets.

- Generate one million KPI records
- Configure Hadoop HDFS
- Implement MapReduce
- Implement Spark RDD and Spark SQL
- Compare CSV and Parquet
- Integrate MongoDB

Status: Completed

### Sprint 3 - Analytics and Prediction

Goal: Analyze network behavior and predict throughput.

- Data cleaning
- Exploratory data analysis
- Statistical hypothesis testing
- Random Forest regression
- Deep Neural Network
- Model performance comparison

Status: Completed

### Sprint 4 - AI Integration and Testing

Goal: Improve functionality and software quality.

- GPT ticket assistant
- Offline demonstration
- Unit and integration testing
- System and acceptance testing
- Selenium automation
- JMeter performance testing
- Security and timeout checks

Status: Live GPT validation and additional security review pending.

### Sprint 5 - DevOps and Automation

Goal: Automate application delivery.

- Dockerfile creation
- Container health checks
- Resource monitoring
- Container logging
- GitHub Actions
- Automated testing
- Docker image delivery

Status: Completed

### Sprint 6 - Documentation and Delivery

Goal: Prepare final project deliverables.

- Requirements documentation
- Use case diagram
- Software quality documentation
- Final reports
- README updates
- Presentation
- Electronic poster
- Demonstration rehearsal

Status: In Progress

## 7. Proposed Scrum Events

| Event | Purpose | Frequency |
|---|---|---|
| Sprint Planning | Select tasks and define objectives | Sprint start |
| Daily Scrum | Review progress and obstacles | Daily |
| Sprint Review | Demonstrate completed features | Sprint end |
| Retrospective | Identify improvements | Sprint end |

## 8. Definition of Done

A development task is considered complete when:

- The required functionality is implemented.
- Relevant tests pass.
- No known critical defects remain.
- Documentation is updated.
- Changes are committed to GitHub.
- Applicable CI checks pass.
- Changes are merged into the main branch.

## 9. Version Control

Git and GitHub are used for version control.

| Branch | Purpose |
|---|---|
| main | Stable project version |
| feature/gpt-integration | GPT assistant development |
| feature/software-testing | Testing and security checks |
| feature/docker-ci | Docker and CI/CD automation |
| feature/project-documentation | Project documentation |

## 10. Risk Management

| Risk | Mitigation |
|---|---|
| API credit limitations | Offline demonstration and mocked tests |
| API timeout | Configure timeout protection |
| Large dataset processing time | Use Spark and Parquet |
| Dependency conflicts | Pin library versions |
| Deployment inconsistency | Use Docker |
| Software regression | Automated CI testing |
| Credential exposure | Environment variables and Git exclusions |
| Single DataNode failure | Maintain reproducible dataset generation |

## 11. Progress Tracking

Development progress is tracked using Git commits,
feature branches, pull requests, automated test results
and GitHub Actions workflow history.

## 12. Lessons Learned

- Automated testing improves confidence in software changes.
- Docker simplifies application deployment.
- Parquet reduces storage requirements.
- Distributed processing introduces startup overhead.
- External APIs require error and timeout handling.
- CI/CD improves repeatability and software delivery.
