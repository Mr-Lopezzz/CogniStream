import polars as pl

from processing.activity_metrics import calculate_activity_metrics


def create_sample_data():
    return pl.DataFrame({
        "developer_id": [
            "DEV002",
            "DEV001",
            "DEV001",
            "DEV002",
            "DEV001",
            "DEV002",
            "DEV001",
            "DEV002",
            "DEV001",
            "DEV002"
        ],
        "event_type": [
            "coding",
            "coding",
            "slack_message",
            "meeting",
            "commit",
            "code_review",
            "ci_alert",
            "break",
            "coding",
            "coding"
        ],
        "duration_minutes": [
            60,
            45,
            10,
            30,
            15,
            20,
            5,
            15,
            90,
            40
        ]
    })


def test_calculates_total_events():
    df = create_sample_data()

    metrics = calculate_activity_metrics(df)

    dev001 = metrics.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001["total_events"][0] == 5


def test_calculates_coding_events_and_minutes():
    df = create_sample_data()

    metrics = calculate_activity_metrics(df)

    dev001 = metrics.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001["coding_events"][0] == 2
    assert dev001["coding_minutes"][0] == 135


def test_counts_other_activity_types():
    df = create_sample_data()

    metrics = calculate_activity_metrics(df)

    dev001 = metrics.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001["slack_messages"][0] == 1
    assert dev001["meeting_events"][0] == 0
    assert dev001["commits"][0] == 1
    assert dev001["code_reviews"][0] == 0
    assert dev001["ci_alerts"][0] == 1
    assert dev001["break_events"][0] == 0


def test_metrics_are_sorted_by_developer_id():
    df = create_sample_data()

    metrics = calculate_activity_metrics(df)

    developer_ids = metrics["developer_id"].to_list()

    assert developer_ids == ["DEV001", "DEV002"]


def test_metrics_include_all_expected_columns():
    df = create_sample_data()

    metrics = calculate_activity_metrics(df)

    expected_columns = [
        "developer_id",
        "total_events",
        "coding_events",
        "coding_minutes",
        "slack_messages",
        "meeting_events",
        "commits",
        "code_reviews",
        "ci_alerts",
        "break_events"
    ]

    assert metrics.columns == expected_columns
