# CogniStream — Developer Flow-State & Cognitive Load Analytics

CogniStream is a developer activity analytics platform that explores software development work patterns through activity-event data.

It analyzes coding activity, interruptions, context switching, potential focus periods, and an experimental cognitive-load indicator, then presents the results through an interactive React dashboard.

The platform combines Python-based analytics, Polars data processing, Apache Airflow orchestration, ClickHouse analytical storage, FastAPI backend services, and React dashboard visualization.

> **Important:** The current project uses simulated activity data. Flow-state and cognitive-load values are analytical proxies inferred from events; they are not direct, clinical, or validated measurements of a developer's mental state or productivity.

## Objectives

- Understand how developer activity is distributed across event types.
- Identify potential uninterrupted coding periods.
- Measure activity transitions as a context-switching proxy.
- Calculate an experimental, activity-based cognitive-load indicator.
- Present team-level and individual developer metrics in a dashboard.
- Convert raw developer activity events into meaningful analytical insights.
- Store developer activity events and aggregated metrics in ClickHouse.
- Automate data processing and synchronization through Apache Airflow.
- Provide analytics through REST API endpoints.

## Technology Stack

| Area | Technology |
|---|---|
| Programming | Python |
| Data Processing | Polars, Pandas, NumPy |
| Workflow Orchestration | Apache Airflow 3.4.1 |
| Backend API | FastAPI |
| API Server | Uvicorn |
| Frontend | React, Vite |
| UI and Charts | Tailwind CSS, Tremor |
| Analytical Database | ClickHouse |
| Database Connectivity | clickhouse-connect |
| Containerization | Docker, Docker Compose |
| Configuration | python-dotenv |
| Automated Testing | Pytest, FastAPI TestClient |
| Development | VS Code, Python virtual environment, Node.js, npm |

## System Architecture

CogniStream follows a modular analytics architecture with automated workflow orchestration.

```mermaid
flowchart TD
    A[Mock Developer Activity Generator]
    B[Raw Activity CSV]
    C[Apache Airflow DAG]
    D[Data Validation]
    E[Data Cleaning]
    F[Python + Polars Analytics]
    G[Activity Metrics]
    H[Flow-State Detection]
    I[Context-Switch Analysis]
    J[Cognitive-Load Analysis]
    K[Dashboard Data Builder]
    L[ClickHouse Database]
    M[FastAPI Backend]
    N[React + Tremor Dashboard]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> G
    E --> H
    E --> I
    G --> J
    I --> J
    G --> K
    H --> K
    I --> K
    J --> K
    K --> L
    B --> L
    L <--> M
    M --> N
```

Apache Airflow orchestrates the processing workflow, while ClickHouse stores activity events and aggregated developer metrics. FastAPI provides the backend services consumed by the React dashboard.

## Project Structure

```text
CogniStream/
├── airflow/
│   ├── dags/
│   │   └── cognistream_pipeline.py
│   ├── logs/
│   ├── plugins/
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── backend/
│   ├── main.py
│   ├── clickhouse_client.py
│   ├── main_backup.py
│   └── main_before_developer_events.py
│
├── data/
│   ├── raw/
│   │   └── developer_activity.csv
│   ├── processed/
│   │   └── developer_activity_clean.csv
│   └── reports/
│       ├── cognistream_dashboard_data.csv
│       ├── cognitive_load_report.csv
│       ├── context_switch_report.csv
│       ├── context_transition_summary.csv
│       ├── developer_activity_metrics.csv
│       └── flow_state_report.csv
│
├── docs/
│   ├── architecture.md
│   ├── api_documentation.md
│   └── methodology.md
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── assets/
│       ├── App.jsx
│       ├── App.css
│       ├── index.css
│       └── main.jsx
│
├── infrastructure/
│   └── clickhouse/
│       ├── docker-compose.yml
│       └── .env
│
├── ingestion/
│   └── mock_data_generator.py
│
├── processing/
│   ├── data_validator.py
│   ├── data_cleaner.py
│   ├── activity_metrics.py
│   ├── flow_state_detector.py
│   ├── context_switch_analyzer.py
│   ├── cognitive_load_analyzer.py
│   └── dashboard_data_builder.py
│
├── tests/
│   ├── test_api.py
│   ├── test_activity_metrics.py
│   ├── test_cognitive_load_analyzer.py
│   ├── test_context_switch_analyzer.py
│   ├── test_dashboard_data_builder.py
│   ├── test_data_cleaner.py
│   ├── test_data_validator.py
│   └── test_flow_state_detector.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

Generated files, dependencies, local configuration, and additional development files may not be shown.

The ClickHouse `.env` file contains credentials and must never be committed to version control.

## Technical Documentation

Detailed project documentation:

- [System Architecture](docs/architecture.md) — System design, components, database integration, and data flow.
- [API Documentation](docs/api_documentation.md) — Backend endpoints, response structures, and error handling.
- [Analytical Methodology](docs/methodology.md) — Data processing, flow-state detection, context switching, and cognitive-load calculations.

## Data Pipeline

CogniStream uses a multi-stage analytics workflow:

1. **Mock Data Generation:** Creates simulated developer activity events for five developers.
2. **Data Validation:** Checks dataset structure, expected columns, event types, and developer records.
3. **Data Cleaning:** Parses timestamps, handles invalid or duplicate records, sorts the data, and writes a cleaned CSV.
4. **Activity Metrics:** Summarizes coding time, commits, Slack messages, meetings, code reviews, CI alerts, breaks, and event totals.
5. **Potential Flow Detection:** Identifies candidate coding periods using duration and interruption rules.
6. **Context-Switch Analysis:** Counts transitions between consecutive activity types.
7. **Cognitive-Load Indicator:** Combines normalized activity indicators into an experimental score and category.
8. **Dashboard Dataset:** Combines analytical reports into a developer-level CSV dataset.
9. **ClickHouse Synchronization:** Loads the latest aggregated dashboard dataset into ClickHouse.
10. **API and Frontend:** FastAPI retrieves analytics from ClickHouse and provides them to the React dashboard.

## Apache Airflow Orchestration

CogniStream uses Apache Airflow to automate its analytics pipeline.

**DAG name:** `cognistream_pipeline`

**Execution schedule:** Daily (`@daily`)

**Orchestration environment:** Docker-based Apache Airflow 3.4.1.

### DAG Task Workflow

| Task | Responsibility |
|---|---|
| validate_raw_data | Validates the raw activity dataset |
| clean_activity_data | Cleans and prepares activity records |
| calculate_activity_metrics | Calculates developer activity metrics |
| detect_flow_states | Identifies potential flow periods |
| analyze_context_switches | Analyzes activity transitions |
| analyze_cognitive_load | Calculates experimental load indicators |
| build_dashboard_dataset | Generates the consolidated dashboard dataset |
| sync_dashboard_to_clickhouse | Synchronizes dashboard metrics into ClickHouse |

Activity metrics, flow detection, and context-switch analysis execute in parallel after cleaning. Their dependencies are respected before the cognitive-load and dashboard-building stages.

### Running Airflow

From the project root, make sure Docker Desktop is running.

Start the Airflow service:

```powershell
docker compose -f .\airflow\docker-compose.yml up -d --build
```

Check the container:

```powershell
docker ps
```

Open the local Airflow interface:

http://localhost:8080

### Verify the DAG

List available DAGs:

```powershell
docker exec cognistream-airflow airflow dags list
```

Check import errors:

```powershell
docker exec cognistream-airflow airflow dags list-import-errors
```

### Trigger the Pipeline Manually

```powershell
docker exec cognistream-airflow airflow dags trigger cognistream_pipeline
```

Check DAG runs:

```powershell
docker exec cognistream-airflow airflow dags list-runs cognistream_pipeline
```

Check individual task states using the DAG run ID:

```powershell
docker exec cognistream-airflow airflow tasks states-for-dag-run cognistream_pipeline <DAG_RUN_ID>
```

The DAG is also configured for daily scheduling.

> **Development security note:** The current standalone Airflow configuration is intended for local development and testing. Production deployment requires stronger authentication, authorization, secret management, and infrastructure configuration.

## Current Sample Results

The following metrics represent the current simulated dataset.

| Metric | Current Result |
|---|---:|
| Simulated Activity Records | 600 |
| Developers | 5 |
| Total Recorded Coding Time | 4,698 minutes (78.3 hours) |
| Potential Flow Blocks | 5 |
| Context Switches | 431 |
| Average Cognitive-Load Indicator | 66.9 / 100 |
| Cognitive-Load Categories | 3 Moderate, 2 High |

These figures describe the current mock dataset and may change when data is regenerated or analysis rules are updated.

## Understanding the Indicators

- **Potential Flow Block:** A candidate period that meets the current coding-duration and interruption rules. It is not proof that a developer was psychologically in a flow state.
- **Context Switch:** A transition between consecutive recorded event types. It is a workflow-change proxy, not a direct measurement of attention.
- **Cognitive-Load Indicator:** An experimental score based on activity and transition indicators. It is not a validated cognitive-load scale.

The current flow detector uses:

- Minimum flow block duration: 90 minutes.
- Maximum idle gap: 10 minutes.
- Interruption events including Slack, meetings, code reviews, CI alerts, and breaks.

Cognitive-load values are normalized using internal reference values and weighted activity indicators. Scores and categories depend on the dataset being analyzed.

## ClickHouse Database Integration

CogniStream uses ClickHouse as its analytical database.

**Database:** `cognistream`

Two primary tables are implemented.

### 1. Developer Activity Events

`cognistream.developer_events`

Stores individual developer activity records.

Fields include:

- developer_id
- timestamp
- event_type
- duration_minutes
- repository
- source

### 2. Developer Dashboard Metrics

`cognistream.developer_dashboard_metrics`

Stores aggregated developer analytics, including:

- Total events and coding events.
- Coding minutes.
- Slack messages and meeting events.
- Context switches.
- Cognitive-load indicators and categories.
- Potential flow blocks.
- Flow coding minutes.
- Flow block rates.

### Database Connectivity

The Python backend connects to ClickHouse using `clickhouse-connect`.

Connection configuration:

`backend/clickhouse_client.py`

Database credentials are loaded from:

`infrastructure/clickhouse/.env`

Docker Compose is used to run the local ClickHouse service.

The Airflow container receives the required ClickHouse connection configuration through its environment.

## Run Locally

Open the `CogniStream` folder in VS Code.

The application uses separate services for ClickHouse, Airflow, FastAPI, and the React frontend.

### Prerequisites

- Python 3.13
- Node.js and npm
- Docker Desktop
- Docker Compose

### 1. Start ClickHouse

```powershell
docker compose --env-file infrastructure/clickhouse/.env -f infrastructure/clickhouse/docker-compose.yml up -d
```

Verify:

```powershell
docker ps
```

ClickHouse services:

- HTTP port: `8123`
- Native port: `9000`
- Database: `cognistream`

### 2. Start Airflow

```powershell
docker compose -f .\airflow\docker-compose.yml up -d
```

Airflow interface:

http://localhost:8080

### 3. Start the FastAPI Backend

Open Terminal 1 in the project root.

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start the backend:

```powershell
python -m uvicorn backend.main:app --reload
```

Backend URLs:

- API Root: http://127.0.0.1:8000/
- Health Check: http://127.0.0.1:8000/health
- ClickHouse Health: http://127.0.0.1:8000/api/clickhouse/health
- ClickHouse Dashboard: http://127.0.0.1:8000/api/clickhouse/dashboard
- API Documentation: http://127.0.0.1:8000/docs

Keep Terminal 1 running.

### 4. Start the React Frontend

Open Terminal 2 and navigate to the frontend directory:

```powershell
cd frontend
```

Install dependencies if needed:

```powershell
npm install
```

Start the development server:

```powershell
npm run dev
```

Open the local URL printed by Vite, normally:

http://localhost:5173/

Keep Terminal 2 running.

## Rebuild the Analytics Reports

To regenerate the dataset and analytical reports manually, run these commands in order from the project root:

```powershell
.\.venv\Scripts\python.exe ingestion/mock_data_generator.py
.\.venv\Scripts\python.exe processing/data_validator.py
.\.venv\Scripts\python.exe processing/data_cleaner.py
.\.venv\Scripts\python.exe processing/activity_metrics.py
.\.venv\Scripts\python.exe processing/flow_state_detector.py
.\.venv\Scripts\python.exe processing/context_switch_analyzer.py
.\.venv\Scripts\python.exe processing/cognitive_load_analyzer.py
.\.venv\Scripts\python.exe processing/dashboard_data_builder.py
```

Regenerating mock data changes the input and may change all downstream results.

**Important:** Running the scripts manually rebuilds CSV reports but does not itself synchronize ClickHouse. The Airflow DAG performs the dashboard synchronization as its final task.

## API Endpoints

### CSV-Based Developer Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome and status message |
| GET | `/health` | General API health check |
| GET | `/api/developers` | Returns all developer analytics from CSV |
| GET | `/api/developers/{developer_id}` | Returns one developer's CSV analytics |

### ClickHouse-Based Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/clickhouse/health` | Checks ClickHouse connectivity |
| GET | `/api/clickhouse/events` | Retrieves developer activity events |
| GET | `/api/clickhouse/developers/{developer_id}/events` | Retrieves events for an individual developer |
| GET | `/api/clickhouse/dashboard` | Returns aggregated developer dashboard metrics |

The ClickHouse event endpoints support a `limit` query parameter between 1 and 1000.

For full endpoint details, see [API Documentation](docs/api_documentation.md).

## Dashboard Features

The CogniStream React dashboard provides an interactive interface for exploring developer activity and analytical results.

### Overview and KPIs

- API connection status and developer count.
- Total activity events.
- Total recorded coding time.
- Potential flow blocks.
- Average cognitive-load indicator.

### Data Visualizations

- Context switches by developer.
- Developers grouped by cognitive-load category.
- Developer activity and comparisons.
- Activity breakdown and analytical insights.

### Developer Analytics

- Interactive developer selection.
- Individual developer detail view.
- Developer comparison functionality.
- Developer ranking based on displayed activity metrics.

### Additional Features

- Project Overview section.
- Analytical insights based on activity patterns.
- Downloadable CSV reports.
- Interactive dashboard layout with responsive styling.

## Automated Testing

CogniStream includes an automated testing suite built using Pytest and FastAPI TestClient.

### Test Coverage

- API endpoints and error handling.
- ClickHouse API endpoint responses.
- Data validation.
- Data cleaning.
- Developer activity metrics.
- Flow-state detection.
- Context-switch analysis.
- Cognitive-load analysis.
- Dashboard data generation.

### Running Tests

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

### Latest Verified Test Result

**48 passed, 1 warning.**

The warning relates to a Starlette TestClient dependency deprecation and does not cause test failures.

The ClickHouse API tests use mocked database responses to verify endpoint behavior.

## Airflow Pipeline Verification

The initial end-to-end Airflow integration test completed successfully.

| Verification | Result |
|---|---|
| DAG Import Check | No import errors |
| DAG Registration | Successful |
| DAG Unpause | Successful |
| Manual DAG Trigger | Successful |
| Raw Data Validation | Success |
| Data Cleaning | Success |
| Activity Metrics | Success |
| Flow-State Detection | Success |
| Context-Switch Analysis | Success |
| Cognitive-Load Analysis | Success |
| Dashboard Data Generation | Success |
| ClickHouse Synchronization | Success |

**All 8 pipeline tasks completed successfully in the verified manual DAG run.**

The ClickHouse dashboard table was subsequently checked and contained five developer records.

## Planned Improvements

- Integrate authorized real-world developer activity sources such as GitHub, Jira, Slack, and IDE activity data.
- Improve flow-state detection and evaluate it against varied activity patterns.
- Review and refine the experimental cognitive-load scoring method.
- Add stronger data-quality checks and validation reports.
- Introduce incremental database updates and synchronization.
- Improve dashboard performance and bundle optimization.
- Add stronger authentication, security, and access control.
- Improve deployment and production readiness.
- Expand monitoring and failure-recovery capabilities for scheduled workflows.

## Privacy and Responsible Use

The current dataset is simulated and does not represent real employee monitoring.

If real developer activity data is introduced:

- Obtain appropriate authorization and consent.
- Minimize the amount of collected data.
- Protect developer identifiers and sensitive information.
- Define appropriate data-retention rules.
- Communicate clearly how the data will be used.
- Do not use experimental scores as the sole basis for employee evaluation or performance decisions.

## Project Status

**Current milestone: Core application implemented, Airflow orchestration integrated, ClickHouse synchronization verified, and automated tests passing.**

### Completed Components

- Python-based developer activity data ingestion.
- Data validation and cleaning pipeline.
- Developer activity metrics and analytics.
- Rule-based potential flow-state detection.
- Context-switch analysis.
- Experimental cognitive-load indicator.
- Consolidated dashboard dataset generation.
- ClickHouse database setup using Docker Compose.
- Developer activity and dashboard metrics tables.
- Python ClickHouse database connectivity.
- FastAPI backend with CSV and ClickHouse endpoints.
- Interactive React dashboard connected to ClickHouse.
- Developer comparisons and CSV downloads.
- Apache Airflow Docker-based orchestration.
- Scheduled analytics DAG.
- Automated dashboard synchronization into ClickHouse.
- Successful end-to-end Airflow pipeline execution.
- Automated test suite with 48 passing tests.
- Technical documentation covering architecture, API endpoints, and analytical methodology.

### Current Verification

- Backend automated tests: **48 passed**.
- Frontend lint checks: Passed.
- Frontend production build: Successful.
- Local API and dashboard integration: Verified.
- ClickHouse database connectivity: Verified.
- Airflow DAG import: No errors.
- Airflow pipeline execution: **8 of 8 tasks successful**.
- ClickHouse dashboard records: **5 verified**.

### Remaining Work

- Real-world activity data integration with appropriate consent.
- Further analytical validation.
- Incremental data synchronization.
- Production security and deployment.
- Performance optimization and expanded monitoring.

**Project status:** Core implementation and automated orchestration are implemented and verified in the local development environment. Real-world data integration and production deployment remain future work.

---

*CogniStream — Exploring Developer Work Patterns Through Data Analytics.*