from datetime import datetime, timedelta
from pathlib import Path
import os

import polars as pl
import clickhouse_connect

from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator


PROJECT_ROOT = Path("/opt/cognistream")
PROCESSING_DIR = PROJECT_ROOT / "processing"
REPORTS_DIR = PROJECT_ROOT / "data" / "reports"

DASHBOARD_FILE = REPORTS_DIR / "cognistream_dashboard_data.csv"


def sync_dashboard_to_clickhouse():
    """Replace the ClickHouse dashboard snapshot with the latest CSV."""

    if not DASHBOARD_FILE.exists():
        raise FileNotFoundError(
            f"Dashboard dataset not found: {DASHBOARD_FILE}"
        )

    df = pl.read_csv(DASHBOARD_FILE)

    if df.is_empty():
        raise ValueError("Dashboard dataset is empty. Sync cancelled.")

    password = os.getenv("CLICKHOUSE_PASSWORD")

    if not password:
        raise ValueError("CLICKHOUSE_PASSWORD is not configured.")

    client = clickhouse_connect.get_client(
        host="host.docker.internal",
        port=8123,
        username="cognistream",
        password=password,
        database="cognistream",
    )

    try:
        table_columns = [
            row[0]
            for row in client.query(
                """
                SELECT name
                FROM system.columns
                WHERE database = 'cognistream'
                  AND table = 'developer_dashboard_metrics'
                ORDER BY position
                """
            ).result_rows
        ]

        if not table_columns:
            raise RuntimeError(
                "ClickHouse dashboard table was not found."
            )

        if set(df.columns) != set(table_columns):
            raise ValueError(
                "CSV and ClickHouse table columns do not match. "
                f"CSV: {df.columns}; ClickHouse: {table_columns}"
            )

        ordered_df = df.select(table_columns)
        rows = ordered_df.rows()

        # Replace the previous dashboard snapshot.
        client.command(
            "TRUNCATE TABLE cognistream.developer_dashboard_metrics"
        )

        client.insert(
            "developer_dashboard_metrics",
            rows,
            column_names=table_columns,
        )

        inserted_count = client.query(
            "SELECT count() FROM cognistream.developer_dashboard_metrics"
        ).result_rows[0][0]

        if inserted_count != len(rows):
            raise RuntimeError(
                f"Expected {len(rows)} rows, found {inserted_count}."
            )

        print(
            "ClickHouse dashboard synchronization successful. "
            f"Rows inserted: {inserted_count}"
        )

    finally:
        client.close()


default_args = {
    "owner": "cognistream",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}


with DAG(
    dag_id="cognistream_pipeline",
    description="Automated developer activity analytics and ClickHouse synchronization",
    default_args=default_args,
    start_date=datetime(2026, 12, 31),
    schedule="@daily",
    catchup=False,
    tags=["cognistream", "analytics", "clickhouse"],
) as dag:

    validate_data = BashOperator(
        task_id="validate_raw_data",
        bash_command=(
            f"python {PROCESSING_DIR}/data_validator.py"
        ),
    )

    clean_data = BashOperator(
        task_id="clean_activity_data",
        bash_command=(
            f"python {PROCESSING_DIR}/data_cleaner.py"
        ),
    )

    activity_metrics = BashOperator(
        task_id="calculate_activity_metrics",
        bash_command=(
            f"python {PROCESSING_DIR}/activity_metrics.py"
        ),
    )

    flow_detection = BashOperator(
        task_id="detect_flow_states",
        bash_command=(
            f"python {PROCESSING_DIR}/flow_state_detector.py"
        ),
    )

    context_analysis = BashOperator(
        task_id="analyze_context_switches",
        bash_command=(
            f"python {PROCESSING_DIR}/context_switch_analyzer.py"
        ),
    )

    cognitive_analysis = BashOperator(
        task_id="analyze_cognitive_load",
        bash_command=(
            f"python {PROCESSING_DIR}/cognitive_load_analyzer.py"
        ),
    )

    build_dashboard = BashOperator(
        task_id="build_dashboard_dataset",
        bash_command=(
            f"python {PROCESSING_DIR}/dashboard_data_builder.py"
        ),
    )

    clickhouse_sync = PythonOperator(
        task_id="sync_dashboard_to_clickhouse",
        python_callable=sync_dashboard_to_clickhouse,
    )

    # Define the processing dependencies.
    validate_data >> clean_data

    clean_data >> [
        activity_metrics,
        flow_detection,
        context_analysis,
    ]

    [activity_metrics, context_analysis] >> cognitive_analysis

    [
        activity_metrics,
        flow_detection,
        context_analysis,
        cognitive_analysis,
    ] >> build_dashboard

    build_dashboard >> clickhouse_sync
