import csv
import os
from datetime import datetime

defectPath = "outputs/defects/defects.csv"

def ensureOutputDirs():
    os.makedirs("outputs/defects", exist_ok=True)
    os.makedirs("outputs/visualizations", exist_ok=True)

def initDefectFile():
    ensureOutputDirs()
    if not os.path.exists(defectPath):
        with open(defectPath, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["bugId", "module", "endpoint", "bugType", "severity", "foundPhase", "fixTime", "timestamp"])

def getNextId():
    if not os.path.exists(defectPath):
        return 1
    
    with open(defectPath, 'r') as f:
        lines = f.readlines()
        return len(lines)

def logDefect(module, endpoint, bugType, severity, fixTime):
    initDefectFile()
    
    bugId = getNextId()
    timestamp = datetime.now().isoformat()
    
    with open(defectPath, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([bugId, module, endpoint, bugType, severity, "testing", fixTime, timestamp])
