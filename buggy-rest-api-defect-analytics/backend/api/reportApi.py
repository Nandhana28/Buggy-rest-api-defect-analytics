from fastapi import APIRouter

router = APIRouter()

data = {
    "sales": [100, 200, 150, 0],
    "users": [10, 20, 15, 5]
}

@router.get("/report")
def getReport(reportType: str = "sales"):
    if reportType not in data:
        return {"error": "Invalid"}
    
    values = data[reportType]
    total = sum(values)
    average = total / len(values)
    
    return {
        "type": reportType,
        "total": total,
        "average": average,
        "max": max(values),
        "min": min(values)
    }
