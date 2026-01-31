import pytest
from fastapi.testclient import TestClient
from api.mainApi import app
from defectData.defectLogger import logDefect

client = TestClient(app)

def test_loginValid():
    response = client.post("/api/auth/login?username=user1&password=pass123")
    assert response.status_code == 200
    data = response.json()
    if data["token"] is None:
        logDefect("auth", "/login", "validation", "Major", 2)
        pytest.fail("Token is null")

def test_loginInvalid():
    response = client.post("/api/auth/login?username=invalid&password=wrong")
    if response.status_code == 200:
        logDefect("auth", "/login", "logic", "Major", 1)
        pytest.fail("Invalid login returns 200")
    assert response.status_code == 401

def test_loginUser2():
    response = client.post("/api/auth/login?username=user2&password=pass456")
    assert response.status_code == 200
    data = response.json()
    assert data["token"] is not None
