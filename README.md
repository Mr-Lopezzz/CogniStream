# CogniStream — Developer Flow-State & Cognitive Load Analytics

CogniStream is a developer activity analytics platform that explores software development work patterns through activity-event data.

It analyzes coding activity, interruptions, context switching, potential focus periods, and an experimental cognitive-load indicator, then presents the results through an interactive React dashboard.

The platform combines Python-based analytics, Polars data processing, ClickHouse analytical storage, FastAPI backend services, and React dashboard visualization.

> **Important:** The current project uses simulated activity data. Flow-state and cognitive-load values are analytical proxies inferred from events; they are not direct, clinical, or validated measurements of a developer's mental state or productivity.

## Objectives

- Understand how developer activity is distributed across event types.
- Identify potential uninterrupted coding periods.
- Measure activity transitions as a context-switching proxy.
- Calculate an experimental, activity-based cognitive-load indicator.
- Present team-level and individual developer metrics in a dashboard.
- Convert raw developer activity events into meaningful analytical insights.
- Store developer activity events and aggregated metrics in ClickHouse.
- Provide analytics through REST API endpoints.

## Technology Stack

| Area | Technology |
|---|---|
| Programming | Python |
| Data Processing | Polars, Pandas, NumPy |
| Backend API | FastAPI |
| API Server | Uvicorn |
| Frontend | React, Vite |
| UI and Charts | Tailwind CSS, Tremor |
| Analytical Database | ClickHouse |
| Database Connectivity | clickhouse-connect |
| Database Deployment | Docker, Docker Compose |
| Configuration | python-dotenv |
| Automated Testing | Pytest, FastAPI TestClient |
| Development | VS Code, Python virtual environment, Node.js, npm |

## System Architecture

CogniStream follows a modular architecture:

```mermaid
flowchart TD
    A[Mock Developer Activity Generator]
    B[Raw Activity CSV]
    C[Data Validation and Cleaning]
    D[Python + Polars Analytics]
    E[Activity Metrics]
    F[Flow-State Detection]
    G[Context-Switch Analysis]
    H[Cognitive-Load Analysis]
    I[Dashboard Data Builder]
    J[Processed Analytics Reports]
    K[ClickHouse Database]
    L[FastAPI Backend]
    M[React + Tremor Dashboard]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    E --> G
    F --> H
    G --> H
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J
    B --> K
    J --> K
    K <--> L
    L --> M
```

*Note: ClickHouse is integrated and currently populated through a separate loading process. Automated Airflow orchestration and synchronization of newly generated analytics are future improvements.*

## Project Structure

```text
CogniStream/
├── airflow/
│   ├── dags/
│   ├── logs/
│   └── plugins/
├── backend/
│   ├── main.py
│   └── clickhouse_client.py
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
├── docs/
│   ├── architecture.md
│   ├── api_documentation.md
│   └── methodology.md
├── frontend/
│   ├── public/
│   └── src/
│       ├── assets/
│       ├── App.jsx
│       ├── App.css
│       ├── index.css
│       └── main.jsx
├── infrastructure/
│   └── clickhouse/
│       ├── docker-compose.yml
│       └── .env
├── ingestion/
│   └── mock_data_generator.py
├── processing/
│   ├── data_validator.py
│   ├── data_cleaner.py
│   ├── activity_metrics.py
│   ├── flow_state_detector.py
│   ├── context_switch_analyzer.py
│   ├── cognitive_load_analyzer.py
│   └── dashboard_data_builder.py
├── tests/
│   ├── test_api.py
│   ├── test_activity_metrics.py
│   ├── test_cognitive_load_analyzer.py
│   ├── test_context_switch_analyzer.py
│   ├── test_dashboard_data_builder.py
│   ├── test_data_cleaner.py
│   ├── test_data_validator.py
│   └── test_flow_state_detector.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: Apache Airflow directories are reserved for future orchestration work. Airflow DAGs and scheduling are not currently implemented. The local ClickHouse `.env` file contains credentials and must not be committed to version control.*

The tree shows the main project files and folders. Dependencies, generated files, and additional local configuration may add further entries.

## Technical Documentation

Detailed project documentation is available below:

- [System Architecture](docs/architecture.md) — System design, components, database integration, and data flow.
- [API Documentation](docs/api_documentation.md) — Backend endpoints, response structures, and error handling.
- [Analytical Methodology](docs/methodology.md) — Data processing, flow-state detection, context switching, and cognitive-load calculations.

## Data Pipeline

CogniStream follows a multi-stage data processing workflow:

1. **Mock Data Generation:** Creates 600 simulated developer activity events for five developers.
2. **Data Validation:** Checks dataset structure, expected columns, event types, and developer records.
3. **Data Cleaning:** Parses timestamps, handles invalid or duplicate records, sorts the data, and writes a cleaned CSV.
4. **Activity Metrics:** Summarizes coding time, commits, Slack messages, meetings, code reviews, CI alerts, breaks, and event totals.
5. **Potential Flow Detection:** Identifies candidate coding periods using duration and interruption rules.
6. **Context-Switch Analysis:** Counts transitions between consecutive activity types.
7. **Cognitive-Load Indicator:** Combines normalized activity indicators into an experimental score and category.
8. **Dashboard Dataset:** Combines analytical reports into a developer-level CSV dataset.
9. **ClickHouse Storage:** Stores developer activity events and aggregated dashboard metrics.
10. **API and Frontend:** FastAPI retrieves analytics from ClickHouse and provides them to the React dashboard.

## Current Sample Results

The following metrics represent the current simulated dataset:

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

Two primary tables are implemented:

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

- Total events and coding events
- Coding minutes
- Slack messages and meeting events
- Context switches
- Cognitive-load indicators and categories
- Potential flow blocks
- Flow coding minutes
- Flow block rates

### Database Connectivity

The Python backend connects to ClickHouse using `clickhouse-connect`.

Connection configuration:

`backend/clickhouse_client.py`

Database credentials are loaded from:

`infrastructure/clickhouse/.env`

Docker Compose is used to run the local ClickHouse service.

## Run Locally

Open the `CogniStream` folder in VS Code.

The application uses separate terminals for the database, backend, and frontend.

### Prerequisites

- Python 3.13
- Node.js and npm
- Docker Desktop
- Docker Compose

### 1. Start ClickHouse

Make sure Docker Desktop is running.

From the project root, start ClickHouse:

```powershell
docker compose --env-file infrastructure/clickhouse/.env -f infrastructure/clickhouse/docker-compose.yml up -d
```

Verify the container:

```powershell
docker ps
```

The ClickHouse service uses:

- HTTP port: `8123`
- Native port: `9000`
- Database: `cognistream`

The local `.env` file must contain the configured ClickHouse credentials.

### 2. Start the FastAPI Backend

Open Terminal 1 in the project root:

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

### 3. Start the React Frontend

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

To regenerate the dataset and analytical reports, run these commands in order from the project root:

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

**Important:** Regenerating the CSV reports does not automatically synchronize the ClickHouse tables. The current database loading process is separate.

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

Run the complete test suite from the project root:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

### Latest Verified Test Result

**48 passed, 1 warning.**

The warning relates to a Starlette TestClient dependency deprecation and does not cause test failures.

The ClickHouse API tests use mocked database responses to verify endpoint behavior.

## Planned Improvements

- Implement Apache Airflow DAGs for automated workflow orchestration.
- Automate ingestion and synchronization of processed analytics into ClickHouse.
- Integrate authorized real-world developer activity sources.
- Improve flow-state detection and evaluate it against varied activity patterns.
- Review and refine the experimental cognitive-load scoring method.
- Add stronger data-quality checks and validation reports.
- Introduce incremental database updates.
- Improve authentication, security, and access control.
- Improve deployment and production readiness.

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

**Current milestone: Core application implemented, ClickHouse integrated, and automated tests passing.**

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
- Automated test suite with 48 passing tests.
- Technical documentation covering architecture, API endpoints, and analytical methodology.

### Current Verification

- Backend automated tests: **48 passed**.
- Frontend lint checks: Passed.
- Frontend production build: Successful.
- Local API and dashboard integration: Verified.
- ClickHouse database connectivity: Verified.

### Remaining Work

- Apache Airflow workflow orchestration.
- Automated synchronization of analytics into ClickHouse.
- Real-world activity data integration with appropriate consent.
- Further analytical validation.
- Production deployment and performance optimization.

**Project status:** Core implementation and ClickHouse integration are complete. Automated orchestration, live data integrations, and production deployment remain future work.

---

*CogniStream — Exploring Developer Work Patterns Through Data Analytics.*