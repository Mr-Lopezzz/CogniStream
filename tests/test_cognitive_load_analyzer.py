import polars as pl

from processing.cognitive_load_analyzer import analyze_cognitive_load


def create_sample_data():
    activity = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002", "DEV003"],
        "total_events": [100, 100, 100],
        "coding_minutes": [300, 250, 200]
    })

    context = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002", "DEV003"],
        "context_switches": [80, 50, 20],
        "slack_related_switches": [32, 20, 8],
        "meeting_related_switches": [16, 10, 4]
    })

    return activity, context


def test_calculates_activity_rates():
    activity, context = create_sample_data()

    report = analyze_cognitive_load(activity, context)

    dev001 = report.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001["context_switch_rate"][0] == 80.0
    assert dev001["slack_switch_rate"][0] == 32.0
    assert dev001["meeting_switch_rate"][0] == 16.0


def test_calculates_weighted_cognitive_load():
    activity, context = create_sample_data()

    report = analyze_cognitive_load(activity, context)

    dev001 = report.filter(
        pl.col("developer_id") == "DEV001"
    )

    expected_score = round(
        80 * 0.50
        + 80 * 0.30
        + 80 * 0.20,
        2
    )

    assert dev001["cognitive_load_indicator"][0] == expected_score


def test_assigns_load_categories():
    activity = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002", "DEV003"],
        "total_events": [100, 100, 100],
        "coding_minutes": [300, 250, 200]
    })

    context = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002", "DEV003"],
        "context_switches": [80, 50, 20],
        "slack_related_switches": [32, 20, 8],
        "meeting_related_switches": [16, 10, 4]
    })

    report = analyze_cognitive_load(activity, context)

    categories = {
        row["developer_id"]: row["load_category"]
        for row in report.iter_rows(named=True)
    }

    assert categories["DEV001"] == "High"
    assert categories["DEV002"] == "Moderate"
    assert categories["DEV003"] == "Low"


def test_normalized_indicators_are_capped_at_100():
    activity = pl.DataFrame({
        "developer_id": ["DEV001"],
        "total_events": [100],
        "coding_minutes": [300]
    })

    context = pl.DataFrame({
        "developer_id": ["DEV001"],
        "context_switches": [150],
        "slack_related_switches": [80],
        "meeting_related_switches": [40]
    })

    report = analyze_cognitive_load(activity, context)

    # All normalized indicators reach the 100-point cap.
    # Therefore, the weighted score must also be 100.
    assert report["cognitive_load_indicator"][0] == 100.0
    assert report["load_category"][0] == "High"


def test_report_is_sorted_by_cognitive_load():
    activity, context = create_sample_data()

    report = analyze_cognitive_load(activity, context)

    scores = report["cognitive_load_indicator"].to_list()

    assert scores == sorted(scores, reverse=True)
