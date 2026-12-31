from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import polars as pl


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "reports"
    / "cognistream_dashboard_data.csv"
)


# Initialize application
app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State and Cognitive Load Analytics API",
    version="1.0.0"
)


# Frontend connection settings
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


# Home endpoint
@app.get("/")
def home():
    return {
        "project": "CogniStream",
        "message": "Developer Analytics API is running!",
        "version": "1.0.0"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CogniStream API"
    }


# Reusable dashboard data loader
def load_dashboard_data() -> pl.DataFrame:
    """
    Load the CogniStream dashboard dataset.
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


# Get all developers
@app.get("/api/developers")
def get_developers():

    df = load_dashboard_data()

    return {
        "total_developers": df.height,
        "developers": df.to_dicts()
    }


# Get individual developer details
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
