from fastapi import APIRouter

router = APIRouter()

users = {
    1: {"id": 1, "name": "Alice"},
    2: {"id": 2, "name": "Bob"},
    3: {"id": 3, "name": "Charlie"}
}

@router.get("/user/{userId}")
def getUser(userId: int):
    if userId not in users:
        return {}
    return users[userId]
