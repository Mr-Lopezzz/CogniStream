from datetime import datetime, timedelta

import polars as pl

from processing.flow_state_detector import detect_flow_blocks


def test_detects_qualifying_flow_block():
    start = datetime(2026, 12, 1, 9, 0)

    df = pl.DataFrame({
        "developer_id": ["DEV001", "DEV001"],
        "timestamp": [
            start,
            start + timedelta(minutes=60)
        ],
        "event_type": ["coding", "coding"],
        "duration_minutes": [60, 45]
    })

    report = detect_flow_blocks(df)

    assert report.height == 1
    assert report["coding_minutes"][0] == 105
    assert report["flow_status"][0] == "Potential Flow Block"


def test_ignores_block_below_minimum():
    start = datetime(2026, 12, 1, 9, 0)

    df = pl.DataFrame({
        "developer_id": ["DEV001"],
        "timestamp": [start],
        "event_type": ["coding"],
        "duration_minutes": [60]
    })

    report = detect_flow_blocks(df)

    assert report.height == 0


def test_interruption_ends_flow_block():
    start = datetime(2026, 12, 1, 9, 0)

    df = pl.DataFrame({
        "developer_id": ["DEV001", "DEV001"],
        "timestamp": [
            start,
            start + timedelta(minutes=100)
        ],
        "event_type": ["coding", "meeting"],
        "duration_minutes": [100, 30]
    })

    report = detect_flow_blocks(df)

    assert report.height == 1
    assert report["coding_minutes"][0] == 100
