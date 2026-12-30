import polars as pl

from processing.dashboard_data_builder import build_dashboard_data


def create_sample_reports():

    activity = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002"],
        "total_events": [100, 80],
        "coding_events": [50, 40],
        "coding_minutes": [600, 450],
        "slack_messages": [20, 15],
        "meeting_events": [10, 8],
        "commits": [8, 6],
        "code_reviews": [5, 4],
        "ci_alerts": [3, 2],
        "break_events": [4, 5]
    })

    flow = pl.DataFrame({
        "developer_id": ["DEV001", "DEV001"],
        "coding_minutes": [100, 120]
    })

    context = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002"],
        "context_switches": [30, 20],
        "slack_related_switches": [12, 8],
        "meeting_related_switches": [5, 4]
    })

    cognitive = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002"],
        "context_switch_rate": [30.0, 25.0],
        "cognitive_load_indicator": [65.0, 45.0],
        "load_category": ["Moderate", "Moderate"]
    })

    return activity, flow, context, cognitive


def test_dashboard_has_all_developers():

    reports = create_sample_reports()

    dashboard = build_dashboard_data(*reports)

    assert dashboard.height == 2


def test_dashboard_has_19_columns():

    reports = create_sample_reports()

    dashboard = build_dashboard_data(*reports)

    assert dashboard.width == 19


def test_dashboard_is_sorted_by_developer():

    reports = create_sample_reports()

    dashboard = build_dashboard_data(*reports)

    assert dashboard["developer_id"].to_list() == [
        "DEV001",
        "DEV002"
    ]


def test_flow_summary_is_aggregated():

    reports = create_sample_reports()

    dashboard = build_dashboard_data(*reports)

    dev001 = dashboard.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001["potential_flow_blocks"].item() == 2
    assert dev001["flow_coding_minutes"].item() == 220


def test_missing_flow_values_are_zero():

    reports = create_sample_reports()

    dashboard = build_dashboard_data(*reports)

    dev002 = dashboard.filter(
        pl.col("developer_id") == "DEV002"
    )

    assert dev002["potential_flow_blocks"].item() == 0
    assert dev002["flow_coding_minutes"].item() == 0


def test_flow_block_rate_is_calculated():

    reports = create_sample_reports()

    dashboard = build_dashboard_data(*reports)

    dev001 = dashboard.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001["flow_block_rate"].item() == 2.0


def test_cognitive_load_values_are_preserved():

    reports = create_sample_reports()

    dashboard = build_dashboard_data(*reports)

    dev001 = dashboard.filter(
        pl.col("developer_id") == "DEV001"
    )

    assert dev001["cognitive_load_indicator"].item() == 65.0
    assert dev001["load_category"].item() == "Moderate"