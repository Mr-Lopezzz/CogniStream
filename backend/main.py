from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import polars as pl

from backend.clickhouse_client import get_clickhouse_client


# ==========================================
# PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "reports"
    / "cognistream_dashboard_data.csv"
)


# ==========================================
# INITIALIZE APPLICATION
# ==========================================

app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State and Cognitive Load Analytics API",
    version="1.0.0"
)


# ==========================================
# FRONTEND CONNECTION SETTINGS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# HOME ENDPOINT
# ==========================================

@app.get("/")
def home():
    return {
        "project": "CogniStream",
        "message": "Developer Analytics API is running!",
        "version": "1.0.0"
    }


# ==========================================
# API HEALTH CHECK
# ==========================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CogniStream API"
    }


# ==========================================
# REUSABLE DASHBOARD DATA LOADER
# ==========================================

def load_dashboard_data() -> pl.DataFrame:
    """
    Load the CogniStream dashboard dataset from CSV.
    """

    if not DATA_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Dashboard dataset not found."
        )

    try:
        df = pl.read_csv(DATA_FILE)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Unable to read dashboard dataset."
        ) from error

    if df.is_empty():
        raise HTTPException(
            status_code=404,
            detail="Dashboard dataset is empty."
        )

    return df


# ==========================================
# GET ALL DEVELOPERS (CSV)
# ==========================================

@app.get("/api/developers")
def get_developers():

    df = load_dashboard_data()

    return {
        "total_developers": df.height,
        "developers": df.to_dicts()
    }


# ==========================================
# GET INDIVIDUAL DEVELOPER DETAILS (CSV)
# ==========================================

@app.get("/api/developers/{developer_id}")
def get_developer(developer_id: str):

    df = load_dashboard_data()

    result = df.filter(
        pl.col("developer_id") == developer_id
    )

    if result.is_empty():
        raise HTTPException(
            status_code=404,
            detail="Developer not found."
        )

    return result.to_dicts()[0]


# ==========================================
# CLICKHOUSE HEALTH CHECK
# ==========================================

@app.get("/api/clickhouse/health")
def clickhouse_health():

    client = None

    try:
        client = get_clickhouse_client()

        version = client.query(
            "SELECT version()"
        ).result_rows[0][0]

        return {
            "status": "connected",
            "database": "cognistream",
            "clickhouse_version": version
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail="ClickHouse connection failed."
        ) from error

    finally:
        if client is not None:
            client.close()


# ==========================================
# GET RAW DEVELOPER ACTIVITY EVENTS
# ==========================================

@app.get("/api/clickhouse/events")
def get_clickhouse_events(limit: int = 100):

    if limit < 1 or limit > 1000:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 1000."
        )

    client = None

    try:
        client = get_clickhouse_client()

        result = client.query(
            """
            SELECT
                developer_id,
                timestamp,
                event_type,
                duration_minutes,
                repository,
                source
            FROM developer_events
            ORDER BY timestamp DESC
            LIMIT {limit:UInt32}
            """,
            parameters={"limit": limit}
        )

        return {
            "total_events_returned": len(result.result_rows),
            "events": [
                dict(zip(result.column_names, row))
                for row in result.result_rows
            ]
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve ClickHouse events."
        ) from error

    finally:
        if client is not None:
            client.close()


# ==========================================
# GET INDIVIDUAL DEVELOPER ACTIVITY EVENTS
# ==========================================

@app.get("/api/clickhouse/developers/{developer_id}/events")
def get_developer_events(developer_id: str, limit: int = 100):

    if limit < 1 or limit > 1000:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 1000."
        )

    client = None

    try:
        client = get_clickhouse_client()

        result = client.query(
            """
            SELECT
                developer_id,
                timestamp,
                event_type,
                duration_minutes,
                repository,
                source
            FROM developer_events
            WHERE developer_id = {developer_id:String}
            ORDER BY timestamp DESC
            LIMIT {limit:UInt32}
            """,
            parameters={
                "developer_id": developer_id,
                "limit": limit
            }
        )

        if not result.result_rows:
            raise HTTPException(
                status_code=404,
                detail="Developer activity not found."
            )

        return {
            "developer_id": developer_id,
            "total_events_returned": len(result.result_rows),
            "events": [
                dict(zip(result.column_names, row))
                for row in result.result_rows
            ]
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve developer activity."
        ) from error

    finally:
        if client is not None:
            client.close()


# ==========================================
# GET PROCESSED DASHBOARD ANALYTICS
# FROM CLICKHOUSE
# ==========================================

@app.get("/api/clickhouse/dashboard")
def get_clickhouse_dashboard():

    client = None

    try:
        client = get_clickhouse_client()

        result = client.query(
            """
            SELECT
                developer_id,
                total_events,
                coding_events,
                coding_minutes,
                slack_messages,
                meeting_events,
                commits,
                code_reviews,
                ci_alerts,
                break_events,
                context_switches,
                slack_related_switches,
                meeting_related_switches,
                context_switch_rate,
                cognitive_load_indicator,
                load_category,
                potential_flow_blocks,
                flow_coding_minutes,
                flow_block_rate
            FROM developer_dashboard_metrics
            ORDER BY developer_id
            """
        )

        developers = [
            dict(zip(result.column_names, row))
            for row in result.result_rows
        ]

        if not developers:
            raise HTTPException(
                status_code=404,
                detail="Dashboard metrics not found."
            )

        return {
            "total_developers": len(developers),
            "developers": developers,
            "data_source": "ClickHouse"
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve dashboard metrics from ClickHouse."
        ) from error

    finally:
        if client is not None:
            client.close()
