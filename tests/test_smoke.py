from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_dashboard_serves_html():
    res = client.get("/")
    assert res.status_code == 200
    assert "Logistics Operations Console" in res.text


def test_list_shipments():
    res = client.get("/api/shipments")
    assert res.status_code == 200
    assert len(res.json()["items"]) >= 1


def test_list_fleet():
    res = client.get("/api/fleet")
    assert res.status_code == 200
    assert len(res.json()["items"]) >= 1


def test_list_dispatch():
    res = client.get("/api/dispatch")
    assert res.status_code == 200
    assert len(res.json()["items"]) >= 1
