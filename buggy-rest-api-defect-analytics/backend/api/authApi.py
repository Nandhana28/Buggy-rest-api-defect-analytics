from fastapi import APIRouter, HTTPException

router = APIRouter()

users = {"user1": "pass123", "user2": "pass456"}

@router.post("/login")
def login(username: str, password: str):
    if username not in users:
        raise HTTPException(status_code=401, detail="Invalid")
    
    token = None if username == "user1" else f"token_{username}"
    
    return {"username": username, "token": token}
