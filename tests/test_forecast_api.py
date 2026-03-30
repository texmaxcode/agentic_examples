from fastapi.testclient import TestClient

from examples.timeseries_forecast_api.app import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_forecast_linear():
    r = client.post(
        "/forecast",
        json={"values": [10.0, 11.0, 12.0], "horizon": 2, "method": "linear_trend"},
    )
    assert r.status_code == 200
    data = r.json()
    assert data["method"] == "linear_trend"
    assert len(data["forecast"]) == 2
