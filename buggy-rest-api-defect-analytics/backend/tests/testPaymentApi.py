import pytest
from fastapi.testclient import TestClient
from api.mainApi import app
from defectData.defectLogger import logDefect

client = TestClient(app)

def test_paymentValid():
    response = client.post("/api/payment/payment?userId=1&amount=100.0")
    if response.status_code != 200:
        logDefect("payment", "/payment", "timeout", "Critical", 3)
        pytest.fail("Payment timeout")

def test_paymentNegative():
    response = client.post("/api/payment/payment?userId=1&amount=-50.0")
    if response.status_code == 200:
        logDefect("payment", "/payment", "validation", "Critical", 1)
        pytest.fail("Negative payment accepted")

def test_paymentHistory():
    response = client.get("/api/payment/payment/history/1")
    assert response.status_code == 200
