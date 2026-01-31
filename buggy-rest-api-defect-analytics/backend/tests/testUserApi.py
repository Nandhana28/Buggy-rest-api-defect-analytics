import pytest
from fastapi.testclient import TestClient
from api.mainApi import app
from defectData.defectLogger import logDefect

client = TestClient(app)

def test_getUserValid():
    response = client.get("/api/user/user/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1

def test_getUserInvalid():
    response = client.get("/api/user/user/999")
    data = response.json()
    if data == {}:
        logDefect("user", "/user/{userId}", "validation", "Minor", 1)
        pytest.fail("Invalid user returns empty")
    assert response.status_code == 404

def test_getUser2():
    response = client.get("/api/user/user/2")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 2
