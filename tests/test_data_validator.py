import polars as pl

from processing.data_validator import analyze_dataset


def create_sample_data():
    return pl.DataFrame({
        "developer_id": [
            "DEV002",
            "DEV001",
            "DEV001",
            "DEV002",
            "DEV003"
        ],
        "timestamp": [
            "2026-12-10T10:00:00",
            "2026-12-10T09:00:00",
            "2026-12-10T11:00:00",
            "2026-12-10T12:00:00",
            "2026-12-10T13:00:00"
        ],
        "event_type": [
            "coding",
            "coding",
            "slack_message",
            "meeting",
            "coding"
        ],
        "duration_minutes": [
            60,
            45,
            10,
            30,
            90
        ]
    })


def test_reports_total_records():
    df = create_sample_data()

    report = analyze_dataset(df)

    assert report["total_records"] == 5


def test_reports_total_columns():
    df = create_sample_data()

    report = analyze_dataset(df)

    assert report["total_columns"] == 4


def test_reports_column_names():
    df = create_sample_data()

    report = analyze_dataset(df)

    assert report["column_names"] == [
        "developer_id",
        "timestamp",
        "event_type",
        "duration_minutes"
    ]


def test_returns_first_five_records():
    df = create_sample_data()

    report = analyze_dataset(df)

    assert report["first_five_records"].equals(df.head(5))


def test_counts_events_by_type():
    df = create_sample_data()

    report = analyze_dataset(df)

    events = {
        row["event_type"]: row["len"]
        for row in report["events_by_type"].iter_rows(named=True)
    }

    assert events == {
        "coding": 3,
        "slack_message": 1,
        "meeting": 1
    }


def test_counts_records_by_developer():
    df = create_sample_data()

    report = analyze_dataset(df)

    developers = {
        row["developer_id"]: row["len"]
        for row in report["records_by_developer"].iter_rows(named=True)
    }

    assert developers == {
        "DEV001": 2,
        "DEV002": 2,
        "DEV003": 1
    }


def test_developer_report_is_sorted():
    df = create_sample_data()

    report = analyze_dataset(df)

    developer_ids = (
        report["records_by_developer"]["developer_id"].to_list()
    )

    assert developer_ids == [
        "DEV001",
        "DEV002",
        "DEV003"
    ]
