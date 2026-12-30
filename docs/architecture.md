# CogniStream — System Architecture

## 1. Project Overview

CogniStream is a developer activity analytics platform designed to analyze software development activity patterns and present indicators related to developer flow state, context switching, and cognitive load.

The application processes simulated developer activity data through a modular Python pipeline, exposes the resulting analytics through a FastAPI backend, and presents the information through an interactive React dashboard.

The project uses a modular architecture that separates data ingestion, processing, API services, and frontend visualization.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Polars, Pandas, NumPy |
| Backend Framework | FastAPI |
| API Server | Uvicorn |
| Frontend Framework | React |
| Build Tool | Vite |
| Styling | Tailwind CSS |
| Testing | Pytest |
| API Testing | FastAPI TestClient |

## 3. High-Level Architecture

The application follows a sequential data processing architecture.

```mermaid
flowchart TD
    A[Mock Developer Activity Generator]
    B[Raw Activity CSV]
    C[Data Validation]
    D[Data Cleaning]
    E[Activity Metrics]
    F[Flow State Detection]
    G[Context Switch Analysis]
    H[Cognitive Load Analysis]
    I[Dashboard Data Builder]
    J[Processed Reports]
    K[FastAPI Backend]
    L[React Dashboard]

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
    J --> K
    K --> L
```

## 4. Main System Components

### 4.1 Data Ingestion

Location: `ingestion/`

File:
- `mock_data_generator.py`

This component generates simulated developer activity records.

The dataset contains 600 activity records representing five developers.

The generated records include:
- Developer ID
- Timestamp
- Event type
- Duration in minutes
- Repository
- Activity source

The generated data is stored in:

`data/raw/developer_activity.csv`

### 4.2 Data Processing

Location: `processing/`

The processing layer contains seven independent Python modules.

| Module | Responsibility |
|---|---|
| `data_validator.py` | Examines dataset structure and data quality |
| `data_cleaner.py` | Cleans, validates and organizes activity records |
| `activity_metrics.py` | Calculates developer activity metrics |
| `flow_state_detector.py` | Identifies potential flow-state blocks |
| `context_switch_analyzer.py` | Analyzes transitions between activities |
| `cognitive_load_analyzer.py` | Calculates cognitive load indicators |
| `dashboard_data_builder.py` | Combines analytical results into dashboard data |

The cleaned activity dataset is stored in:

`data/processed/developer_activity_clean.csv`

### 4.3 Analytics and Report Generation

The processing modules generate analytical reports in:

`data/reports/`

The reports include:

- `developer_activity_metrics.csv`
- `flow_state_report.csv`
- `context_switch_report.csv`
- `context_transition_summary.csv`
- `cognitive_load_report.csv`
- `cognistream_dashboard_data.csv`

The combined dashboard dataset is used by the backend to serve developer analytics.

### 4.4 Backend API

Location: `backend/main.py`

CogniStream uses FastAPI to expose the generated dashboard data through REST API endpoints.

The backend reads the consolidated CSV report using Polars.

**Available endpoints:**

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome information |
| GET | `/health` | API health status |
| GET | `/api/developers` | Retrieves all developer records |
| GET | `/api/developers/{developer_id}` | Retrieves an individual developer record |

The backend includes CORS configuration to allow communication with the frontend development and preview servers.

### 4.5 Frontend Dashboard

Location: `frontend/`

The frontend is developed using React and Vite.

The dashboard retrieves developer analytics from the FastAPI backend and displays information through interactive visual components.

Major dashboard capabilities include:

- Developer activity overview
- Coding activity metrics
- Context-switch analysis
- Cognitive load indicators
- Potential flow-state analysis
- Developer performance comparisons
- Activity breakdowns
- Data export functionality

## 5. Data Flow

The system follows these processing stages:

1. Simulated developer activity is generated.
2. Raw activity records are stored as a CSV file.
3. The validator examines the dataset.
4. The cleaner prepares the activity data.
5. Analytical modules calculate developer activity metrics.
6. Flow-state and context-switch indicators are generated.
7. Cognitive load indicators are calculated.
8. The dashboard data builder combines the analytical outputs.
9. The FastAPI backend serves the consolidated dataset.
10. The React frontend retrieves and visualizes the results.

## 6. Testing Architecture

Location: `tests/`

CogniStream includes automated tests using Pytest.

The test suite covers:

- API endpoints
- Data validation
- Data cleaning
- Activity metrics
- Flow-state detection
- Context-switch analysis
- Cognitive load analysis
- Dashboard data generation

The backend and processing modules are tested independently to improve maintainability and reliability.

## 7. Current Project Limitations

- The current developer activity dataset is simulated rather than collected from live development tools.
- Flow-state and cognitive load values are experimental analytical proxies, not validated measurements of actual mental states or productivity.
- Airflow directories have been created, but workflow orchestration has not yet been implemented.
- The backend currently serves pre-generated CSV reports rather than performing live analytics for every API request.

## 8. Future Improvements

Potential future enhancements include:

- Integration with real developer activity sources.
- Automated data pipeline scheduling.
- Apache Airflow workflow orchestration.
- Database integration for persistent analytics.
- Real-time developer activity monitoring.
- Improved analytics and visualization.
- Authentication and access control.
- Validation of analytical indicators against appropriate real-world research.

## 9. Conclusion

CogniStream demonstrates a modular data analytics architecture that combines Python-based data processing, REST API development, automated testing, and interactive frontend visualization.

The architecture is designed to support future improvements while keeping the ingestion, processing, backend, and frontend responsibilities separate.