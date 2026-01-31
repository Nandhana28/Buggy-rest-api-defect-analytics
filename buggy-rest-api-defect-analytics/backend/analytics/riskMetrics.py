import pandas as pd

severityWeights = {"Critical": 3, "Major": 2, "Minor": 1}

def calculateBugDensity(df):
    if df.empty:
        return pd.Series()
    return df['module'].value_counts()

def calculateSeverityScore(df):
    if df.empty:
        return pd.Series()
    
    df['severityWeight'] = df['severity'].map(severityWeights).fillna(0)
    return df.groupby('module')['severityWeight'].sum()

def identifyHighRiskModules(df):
    if df.empty:
        return pd.DataFrame()
    
    bugDensity = calculateBugDensity(df)
    severityScore = calculateSeverityScore(df)
    
    df['severityWeight'] = df['severity'].map(severityWeights).fillna(0)
    avgFixTime = df.groupby('module')['fixtime'].mean()
    
    riskMetrics = pd.DataFrame({
        'bugCount': bugDensity,
        'severityScore': severityScore,
        'avgFixTime': avgFixTime
    }).fillna(0)
    
    riskMetrics['riskScore'] = (
        riskMetrics['bugCount'] * 0.4 +
        riskMetrics['severityScore'] * 0.4 +
        riskMetrics['avgFixTime'] * 0.2
    )
    
    riskMetrics = riskMetrics.sort_values('riskScore', ascending=False)
    
    print("\nHIGH-RISK MODULES:")
    print(riskMetrics.to_string())
    
    return riskMetrics
