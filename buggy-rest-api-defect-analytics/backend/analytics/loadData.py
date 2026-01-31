import pandas as pd
import os

def loadDefectData(filePath):
    if not os.path.exists(filePath):
        return pd.DataFrame()
    
    try:
        df = pd.read_csv(filePath)
        return df
    except:
        return pd.DataFrame()

def cleanDefectData(df):
    if df.empty:
        return df
    
    df = df.fillna("unknown")
    df.columns = df.columns.str.lower().str.strip()
    df = df.drop_duplicates()
    
    return df
