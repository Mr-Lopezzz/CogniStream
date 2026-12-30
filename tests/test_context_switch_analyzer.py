from datetime import datetime, timedelta

import polars as pl

from processing.context_switch_analyzer import analyze_context_switches


def test_counts_context_switches():
    start = datetime(2026, 12, 1, 9, 0)

    df = pl.DataFrame({
        "developer_id": ["DEV001", "DEV001", "DEV001", "DEV001"],
        "timestamp": [
            start,
            start + timedelta(minutes=30),
            start + timedelta(minutes=60),
            start + timedelta(minutes=90)
        ],
        "event_type": [
            "coding",
            "slack_message",
            "coding",
            "meeting"
        ]
    })

    developer_report, transition_report = analyze_context_switches(df)

    assert developer_report.height == 1
    assert developer_report["total_events"][0] == 4
    assert developer_report["context_switches"][0] == 3


def test_counts_slack_and_meeting_switches():
    start = datetime(2026, 12, 1, 9, 0)

    df = pl.DataFrame({
        "developer_id": ["DEV001"] * 4,
        "timestamp": [
            start,
            start + timedelta(minutes=30),
            start + timedelta(minutes=60),
            start + timedelta(minutes=90)
        ],
        "event_type": [
            "coding",
            "slack_message",
            "coding",
            "meeting"
        ]
    })

    developer_report, _ = analyze_context_switches(df)

    assert developer_report["slack_related_switches"][0] == 2
    assert developer_report["meeting_related_switches"][0] == 1


def test_activity_transition_summary():
    start = datetime(2026, 12, 1, 9, 0)

    df = pl.DataFrame({
        "developer_id": ["DEV001"] * 4,
        "timestamp": [
            start,
            start + timedelta(minutes=30),
            start + timedelta(minutes=60),
            start + timedelta(minutes=90)
        ],
        "event_type": [
            "coding",
            "slack_message",
            "coding",
            "slack_message"
        ]
    })

    _, transition_report = analyze_context_switches(df)

    assert transition_report.height == 2

    coding_to_slack = transition_report.filter(
        (pl.col("from_activity") == "coding")
        & (pl.col("to_activity") == "slack_message")
    )

    assert coding_to_slack["transition_count"][0] == 2


def test_no_switches_for_same_activity():
    start = datetime(2026, 12, 1, 9, 0)

    df = pl.DataFrame({
        "developer_id": ["DEV001", "DEV001", "DEV001"],
        "timestamp": [
            start,
            start + timedelta(minutes=30),
            start + timedelta(minutes=60)
        ],
        "event_type": ["coding", "coding", "coding"]
    })

    developer_report, transition_report = analyze_context_switches(df)

    assert developer_report["context_switches"][0] == 0
    assert transition_report.height == 0
