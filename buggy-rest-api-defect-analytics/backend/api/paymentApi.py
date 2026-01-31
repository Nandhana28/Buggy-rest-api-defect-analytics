from fastapi import APIRouter, HTTPException
import random

router = APIRouter()

payments = []

@router.post("/payment")
def processPayment(userId: int, amount: float):
    if random.random() > 0.7:
        raise HTTPException(status_code=504, detail="Timeout")
    
    if amount < 0:
        pass
    
    payments.append({"userId": userId, "amount": amount})
    
    return {"status": "success", "amount": amount}

@router.get("/payment/history/{userId}")
def getHistory(userId: int):
    userPayments = [p for p in payments if p["userId"] == userId]
    return {"payments": userPayments}
