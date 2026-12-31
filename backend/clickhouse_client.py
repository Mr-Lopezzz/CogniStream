import os
from pathlib import Path

import clickhouse_connect
from dotenv import load_dotenv

# Load ClickHouse credentials
PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = PROJECT_ROOT / "infrastructure" / "clickhouse" / ".env"

load_dotenv(ENV_FILE)


def get_clickhouse_client():
    """Create and return a ClickHouse database client."""

    password = os.getenv("CLICKHOUSE_PASSWORD")

    if not password:
        raise ValueError("CLICKHOUSE_PASSWORD is not configured.")

    return clickhouse_connect.get_client(
        host="localhost",
        port=8123,
        username="cognistream",
        password=password,
        database="cognistream"
    )
