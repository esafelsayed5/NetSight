# NetSight - Software Quality Assurance Plan

## 1. Purpose

The purpose of this plan is to define quality objectives,
testing activities, review procedures and risk management
for the NetSight project.

## 2. Quality Objectives

- Ensure correct network performance calculations.
- Verify database integrity and relationships.
- Maintain reliable dashboard functionality.
- Protect sensitive API credentials.
- Detect software defects through automated testing.
- Support reproducible deployment using Docker.

## 3. Software Quality Attributes

| Attribute | Implementation |
|---|---|
| Functionality | Dashboard and database testing |
| Reliability | Exception handling and timeout protection |
| Performance | Apache JMeter testing |
| Security | Credential protection and security checks |
| Usability | Streamlit navigation and visualization |
| Maintainability | Modular Python source code |
| Portability | Docker containerization |
| Testability | Automated unittest and Selenium tests |
| Availability | Docker health checks |
| Scalability | Processing one million KPI records |

## 4. Testing Strategy

| Testing Type | Tool | Tests Passed |
|---|---|---:|
| Unit Testing | unittest | 4 |
| Integration Testing | unittest | 6 |
| System Testing | Streamlit AppTest | 11 |
| Browser Testing | Selenium | 10 |
| API Security Testing | unittest | 1 |
| Database Security Testing | unittest | 4 |
| Timeout Testing | unittest | 1 |
| Total Automated Tests | | 37 |
| Manual Acceptance Testing | Manual | 9 |

All 37 automated tests passed in the recorded local run.

Total execution time was 18.316 seconds.

## 5. Performance Testing

Apache JMeter was used to evaluate local HTTP
response performance.

| Metric | Result |
|---|---:|
| Virtual Users | 5 |
| Requests | 50 |
| Successful Requests | 50 |
| Failed Requests | 0 |
| Error Rate | 0% |
| Average Response Time | 2.3 ms |
| Minimum Response Time | 1 ms |
| Maximum Response Time | 29 ms |
| Median Response Time | 2 ms |
| 95th Percentile | 4 ms |

The test measured local HTTP responses.
Full browser rendering and production-scale traffic
were outside the scope of this test.

## 6. Code Review Plan

Source code changes are managed through GitHub
feature branches and pull requests.

The review checklist includes:

- Verify functional requirements.
- Check code readability.
- Review database queries.
- Verify exception handling.
- Check for exposed credentials.
- Review automated test results.
- Confirm successful CI checks.

Independent teammate review remains pending.

## 7. Defect Management

The proposed defect management process includes:

1. Identify and document the defect.
2. Reproduce the problem.
3. Determine severity and priority.
4. Implement the correction.
5. Execute regression tests.
6. Verify and document the resolution.

### Recorded Issues

| Issue | Resolution | Status |
|---|---|---|
| Incorrect hypothesis labels | Corrected dashboard labels | Resolved |
| Docker permission error | Configured Docker group access | Resolved |
| Timeout test mock error | Corrected mock request headers | Resolved |
| GitHub workflow permission | Updated token permissions | Resolved |
| Insufficient API credits | Offline demonstration available | Pending |

## 8. Risk Management

| Risk | Impact | Mitigation |
|---|---|---|
| API credential exposure | High | Environment variables and Git exclusions |
| API service failure | High | Exception handling and offline demo |
| API timeout | Medium | 30-second timeout |
| Database corruption | High | Maintain backups and integrity checks |
| Deployment failure | High | Docker and automated CI checks |
| Dependency conflicts | Medium | Version pinning and pip check |
| Performance degradation | Medium | JMeter and resource monitoring |
| DataNode failure | High | Reproducible data generation |
| Incorrect predictions | Medium | Model evaluation and comparison |

Risk impact levels are qualitative project assessments.

## 9. Quality Acceptance Criteria

| Criterion | Target | Result |
|---|---|---|
| Automated tests | 100% pass | 37/37 Passed |
| Manual acceptance tests | 100% pass | 9/9 Passed |
| HTTP error rate | 0% | 0% |
| Average HTTP response | Below 1 second | 2.3 ms |
| Python syntax checks | No syntax errors | 25/25 Passed |
| Docker health check | Healthy | Passed |
| CI/CD workflows | Successful | 3/3 Passed |
| Dependency consistency | No broken requirements | Passed |
| Live GPT evaluation | Successful response | Pending |

## 10. Continuous Integration and Delivery

GitHub Actions automates the following activities:

- Repository checkout
- Python environment setup
- Dependency installation
- Docker image building
- Container health verification
- Automated testing
- Resource monitoring
- Log collection
- Test result uploading
- Docker image delivery on successful main pushes

### Recorded CI/CD Results

| Workflow | Duration | Status |
|---|---|---|
| Feature Branch Push | 2m 34s | Passed |
| Pull Request | 2m 37s | Passed |
| Main Branch Merge | 2m 48s | Passed |

The main branch workflow generated two artifacts.

- Docker Image: 173 MB
- Test Results: 777 Bytes

## 11. Security Assurance

Implemented security controls include:

- Environment variable management.
- Git exclusion of credentials.
- Restricted local environment file permissions.
- Docker build exclusion of environment files.
- Non-root Docker execution.
- Localhost-only Docker port binding.
- API timeout protection.
- Read-only SQLite connection for the dashboard.
- Verified rejection of INSERT, UPDATE and DELETE operations.
- Controlled API exception reporting.
- Mock credentials during automated testing.

Additional database security and application security
validation remain part of the security review.

## 12. Monitoring and Logging

Docker provides container health monitoring,
resource statistics and application logs.

The following local measurements were recorded.

| Resource | Observed Value |
|---|---:|
| CPU Usage | 16.16% |
| Memory Usage | 156.7 MiB |
| Memory Percentage | 2.08% |
| Container Health | Healthy |

These values represent a single monitoring snapshot.

## 13. Quality Improvement

Future improvements include:

- Independent code reviews.
- Additional security testing.
- Live GPT response evaluation.
- Extended performance testing.
- Multi-node distributed processing.

## 14. Conclusion

NetSight passed the recorded automated, acceptance,
performance and deployment checks.

The SQA plan supports repeatable testing,
defect management and continuous improvement.

## 15. Availability and Automatic Recovery Testing

### Objective

Verify that the application automatically recovers
after termination of the main application process.

### Test Environment

- Docker Image: netsight-dashboard:1.1
- Container: netsight-secure
- Host Port: 18503
- Restart Policy: unless-stopped

### Test Procedure

1. Verify that the container is healthy.
2. Record the initial restart count.
3. Terminate the application process using SIGTERM.
4. Wait 45 seconds.
5. Verify the restart count and container health.
6. Check the HTTP health endpoint.

### Results

| Metric | Result |
|---|---|
| Initial Restart Count | 0 |
| Final Restart Count | 1 |
| Container Status | Running |
| Health Status | Healthy |
| HTTP Health Response | OK |
| Automatic Recovery | Passed |

### Conclusion

Docker automatically restarted the application
without manual intervention.

The application was healthy at the 45-second
observation point.

The exact recovery duration was not measured.

This test validates process recovery under the
configured restart policy.
