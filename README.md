# CogniStream — Developer Flow-State & Cognitive Load Analytics

CogniStream explores developer work patterns using activity-event data. It analyzes coding activity, interruptions, context switching, potential focus periods, and an activity-based cognitive-load indicator, then presents the results through an interactive web dashboard.

> **Important:** The current project uses simulated activity data. Flow-state and cognitive-load values are analytical proxies inferred from events; they are not direct, clinical, or validated measurements of a developer's mental state or productivity.

## Objectives

- Understand how developer activity is distributed across event types.
- Identify potential uninterrupted coding periods.
- Measure activity transitions as a context-switching proxy.
- Calculate an experimental, activity-based cognitive-load indicator.
- Present team-level and individual developer metrics in a dashboard.
- Convert raw developer activity events into meaningful analytical insights.

## Technology Stack

| Area | Technology |
|---|---|
| Programming | Python |
| Data Processing | Polars |
| Backend API | FastAPI |
| Frontend | React, Vite |
| UI and Charts | Tailwind CSS, Tremor |
| Data Storage | CSV files |
| API Testing | Pytest, FastAPI TestClient |
| Development | VS Code, Python virtual environment, Node.js, npm |

## Project Structure

```text
CogniStream/
├── airflow/
│   ├── dags/
│   ├── logs/
│   └── plugins/
├── backend/
│   └── main.py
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
│       ├── cognitive_load_report.csv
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
└── README.md
```

*Note: Apache Airflow directories are reserved for future orchestration work. Airflow DAGs and scheduling are not currently implemented.*

The tree shows the main project files and folders. Local configuration files, dependencies, and generated reports may add further entries.

## Technical Documentation

Detailed project documentation is available below:

- [System Architecture](docs/architecture.md) — Overview of the system design, components, and data flow.
- [API Documentation](docs/api_documentation.md) — Backend endpoints, response formats, and error handling.
- [Analytical Methodology](docs/methodology.md) — Data processing, flow-state detection, context switching, and cognitive-load calculations.

## Data Pipeline

CogniStream follows a multi-stage data processing workflow:

1. **Mock Data Generation:** Creates 600 simulated developer activity events for five developers.
2. **Data Validation:** Checks expected columns, event types, and developer records.
3. **Data Cleaning:** Parses timestamps, handles invalid or duplicate records, sorts the data, and writes a cleaned CSV.
4. **Activity Metrics:** Summarizes coding time, commits, Slack messages, meetings, code reviews, CI alerts, breaks, and event totals.
5. **Potential Flow Detection:** Identifies candidate coding periods using duration and interruption rules.
6. **Context-Switch Analysis:** Counts transitions between consecutive activity types.
7. **Cognitive-Load Indicator:** Combines normalized activity-transition indicators into a dataset-relative score and category.
8. **Dashboard Dataset:** Combines analytical reports into one developer-level CSV dataset.
9. **API and Frontend:** FastAPI serves the consolidated analytics data to the React dashboard.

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
- **Cognitive-Load Indicator:** An experimental, dataset-relative score based on activity and transition indicators. It is not a validated cognitive-load scale.

The current flow detector uses a minimum coding-duration threshold of 90 minutes and an interruption-gap rule.

Cognitive-load values are normalized against the current dataset, so scores and categories depend on the data being analyzed.

## Run Locally

Open the `CogniStream` folder in VS Code. Use two separate terminals.

### 1. Start the FastAPI Backend

In Terminal 1, from the project root:

```powershell
cd "C:\Users\nithi\OneDrive\Desktop\Project 2\CogniStream"
.\.venv\Scripts\Activate.ps1
python -m uvicorn backend.main:app --reload
```

If PowerShell blocks virtual-environment activation in this terminal session, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Backend URLs:

- API Root: http://127.0.0.1:8000/
- Health Check: http://127.0.0.1:8000/health
- Developer Data: http://127.0.0.1:8000/api/developers
- API Documentation: http://127.0.0.1:8000/docs

Keep Terminal 1 running.

### 2. Start the React Frontend

Open Terminal 2 and navigate to the frontend directory:

```powershell
cd "C:\Users\nithi\OneDrive\Desktop\Project 2\CogniStream\frontend"
```

If Node.js is not recognized in this terminal, add its installation folder to the current session:

```powershell
$env:Path += ";C:\Program Files\nodejs"
```

Install dependencies if needed, then start Vite:

```powershell
npm install
npm run dev
```

Open the local URL printed by Vite, normally:

http://localhost:5173/

Keep Terminal 2 running.

## Rebuild the Analytics Reports

To regenerate the dataset and analytical reports, run these commands in order from the project root:

```powershell
python ingestion/mock_data_generator.py
python processing/data_validator.py
python processing/data_cleaner.py
python processing/activity_metrics.py
python processing/flow_state_detector.py
python processing/context_switch_analyzer.py
python processing/cognitive_load_analyzer.py
python processing/dashboard_data_builder.py
```

Regenerating mock data changes the input and may change all downstream results. Rebuild the reports before refreshing the dashboard.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome and status message |
| GET | `/health` | Health check |
| GET | `/api/developers` | Returns all developer analytics |
| GET | `/api/developers/{developer_id}` | Returns one developer's analytics |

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
- Developer activity and performance comparisons.
- Activity breakdown and analytical insights.

### Developer Analytics

- Interactive developer selection.
- Individual developer detail view.
- Developer comparison functionality.
- Developer performance ranking based on recorded coding time.

### Additional Features

- Project Overview section.
- Analytical insights based on activity patterns.
- Downloadable CSV reports.
- Interactive dashboard layout with responsive styling.

## Automated Testing

CogniStream includes an automated testing suite built using Pytest and FastAPI TestClient.

The test suite contains 45 automated tests covering the core application components.

### Test Coverage

- API endpoints and error handling.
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

**45 passed, 1 warning.**

The warning relates to a Starlette TestClient dependency deprecation and does not cause test failures.

The test suite helps verify the reliability of the data-processing modules and backend API.

## Planned Improvements

- Expand automated test coverage for data processing and API functionality.
- Improve flow-state detection and evaluate it against varied activity patterns.
- Review and refine the experimental cognitive-load scoring method.
- Add stronger data-quality checks and validation reports.
- Explore scheduled data ingestion with Apache Airflow.
- Evaluate an analytical database such as ClickHouse.
- Explore authorized real-world developer activity integrations with appropriate privacy safeguards and consent.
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

**Current milestone:** The core CogniStream application has been implemented and tested.

### Completed Components

- Python-based developer activity data ingestion.
- Data validation and cleaning pipeline.
- Developer activity metrics and analytics.
- Rule-based potential flow-state detection.
- Context-switch analysis.
- Experimental cognitive-load indicator.
- Consolidated dashboard dataset generation.
- FastAPI backend with developer analytics endpoints.
- Interactive React dashboard with developer comparisons and CSV downloads.
- Automated test suite with 45 passing tests.
- Technical documentation covering system architecture, API endpoints, and analytical methodology.

### Current Verification

- Backend automated tests: 45 passed.
- Frontend lint checks: Passed.
- Frontend production build: Successful.
- Local API and dashboard integration: Verified.

### Planned Improvements

- Apache Airflow workflow orchestration.
- Real-world activity data integration with appropriate consent.
- Further analytical validation.
- Database integration.
- Production deployment and performance optimization.

**Project status:** Core implementation complete. Further improvements and deployment remain future work.