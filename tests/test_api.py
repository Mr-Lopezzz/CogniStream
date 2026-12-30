import polars as pl
import pytest
from fastapi.testclient import TestClient

from backend import main


@pytest.fixture
def client():
    return TestClient(main.app)


@pytest.fixture
def sample_dataset(tmp_path, monkeypatch):
    data_file = tmp_path / "cognistream_dashboard_data.csv"

    df = pl.DataFrame({
        "developer_id": ["DEV001", "DEV002"],
        "total_events": [120, 100],
        "coding_events": [58, 45],
    })

    df.write_csv(data_file)
    monkeypatch.setattr(main, "DATA_FILE", data_file)

    return data_file


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["project"] == "CogniStream"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_developers(client, sample_dataset):
    response = client.get("/api/developers")

    assert response.status_code == 200
    assert response.json()["total_developers"] == 2
    assert len(response.json()["developers"]) == 2


def test_get_single_developer(client, sample_dataset):
    response = client.get("/api/developers/DEV001")

    assert response.status_code == 200
    assert response.json()["developer_id"] == "DEV001"


def test_developer_not_found(client, sample_dataset):
    response = client.get("/api/developers/DEV999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Developer not found."


def test_dataset_missing(client, tmp_path, monkeypatch):
    missing_file = tmp_path / "missing.csv"
    monkeypatch.setattr(main, "DATA_FILE", missing_file)

    response = client.get("/api/developers")

    assert response.status_code == 404
    assert response.json()["detail"] == "Dashboard dataset not found."
