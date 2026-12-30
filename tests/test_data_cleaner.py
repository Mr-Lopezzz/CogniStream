import polars as pl

from processing.data_cleaner import clean_activity_data


def create_sample_data():
    return pl.DataFrame({
        "developer_id": [
            "DEV002",
            "DEV001",
            "DEV001",
            "DEV002",
            "DEV001",
            None,
            "DEV003"
        ],
        "timestamp": [
            "2026-12-10T10:00:00",
            "2026-12-10T09:00:00",
            "2026-12-10T09:00:00",
            "2026-12-10T11:00:00",
            "2026-12-10T12:00:00",
            "2026-12-10T13:00:00",
            "invalid_timestamp"
        ],
        "event_type": [
            "coding",
            "coding",
            "coding",
            "meeting",
            "commit",
            "coding",
            "break"
        ],
        "duration_minutes": [
            60,
            45,
            45,
            30,
            15,
            20,
            10
        ]
    })


def test_converts_timestamp_to_datetime():
    df = create_sample_data()

    cleaned = clean_activity_data(df)

    assert cleaned.schema["timestamp"] == pl.Datetime


def test_removes_records_with_missing_critical_values():
    df = create_sample_data()

    cleaned = clean_activity_data(df)

    assert cleaned["developer_id"].null_count() == 0
    assert cleaned["timestamp"].null_count() == 0
    assert cleaned["event_type"].null_count() == 0


def test_removes_duplicate_records():
    df = create_sample_data()

    cleaned = clean_activity_data(df)

    duplicate_count = cleaned.filter(
        (pl.col("developer_id") == "DEV001")
        & (pl.col("timestamp") == pl.datetime(
            2026, 12, 10, 9, 0, 0
        ))
        & (pl.col("event_type") == "coding")
    ).height

    assert duplicate_count == 1


def test_sorts_records_by_developer_and_timestamp():
    df = create_sample_data()

    cleaned = clean_activity_data(df)

    expected = cleaned.sort(
        ["developer_id", "timestamp"]
    )

    assert cleaned.equals(expected)


def test_cleaned_dataset_has_expected_record_count():
    df = create_sample_data()

    cleaned = clean_activity_data(df)

    # 7 initial rows:
    # 1 missing developer_id
    # 1 invalid timestamp
    # 1 duplicate
    # 4 valid unique rows remain
    assert cleaned.height == 4
