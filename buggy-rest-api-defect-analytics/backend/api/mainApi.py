from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import csv
import os
from . import authApi, userApi, paymentApi, reportApi, analyticsApi

app = FastAPI(title="BuggyAPI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(authApi.router, prefix="/api/auth")
app.include_router(userApi.router, prefix="/api/user")
app.include_router(paymentApi.router, prefix="/api/payment")
app.include_router(reportApi.router, prefix="/api/report")
app.include_router(analyticsApi.router)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/defects")
def getDefects():
    defectPath = "outputs/defects/defects.csv"
    
    if not os.path.exists(defectPath):
        return []
    
    defects = []
    try:
        with open(defectPath, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                defects.append(row)
    except:
        pass
    
    return defects
