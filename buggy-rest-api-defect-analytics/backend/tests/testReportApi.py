import pytest
from fastapi.testclient import TestClient
from api.mainApi import app

client = TestClient(app)

def test_reportSales():
    response = client.get("/api/report/report?reportType=sales")
    assert response.status_code == 200
    data = response.json()
    assert data["type"] == "sales"

def test_reportUsers():
    response = client.get("/api/report/report?reportType=users")
    assert response.status_code == 200
    data = response.json()
    assert data["type"] == "users"

def test_reportInvalid():
    response = client.get("/api/report/report?reportType=invalid")
    assert response.status_code == 200
