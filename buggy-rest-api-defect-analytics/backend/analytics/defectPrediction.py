import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score

severityWeights = {"Critical": 3, "Major": 2, "Minor": 1}

def prepareTrainingData(df):
    if df.empty:
        return None, None
    
    df['severityWeight'] = df['severity'].map(severityWeights).fillna(0)
    
    moduleFeatures = df.groupby('module').agg({
        'bugid': 'count',
        'severityWeight': 'mean',
        'fixtime': 'mean'
    }).reset_index()
    
    moduleFeatures.columns = ['module', 'bugCount', 'avgSeverity', 'avgFixTime']
    moduleFeatures = moduleFeatures.fillna(0)
    
    medianBugCount = moduleFeatures['bugCount'].median()
    moduleFeatures['isHighRisk'] = (moduleFeatures['bugCount'] > medianBugCount).astype(int)
    
    features = moduleFeatures[['bugCount', 'avgSeverity', 'avgFixTime']].values
    labels = moduleFeatures['isHighRisk'].values
    
    return features, labels

def trainModel(features, labels):
    if features is None or len(features) < 2:
        return None
    
    scaler = StandardScaler()
    featuresScaled = scaler.fit_transform(features)
    
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(featuresScaled, labels)
    
    return model, scaler

def predictRisk(model, scaler, testData):
    if model is None:
        return None, None
    
    testDataScaled = scaler.transform(testData)
    predictions = model.predict(testDataScaled)
    probabilities = model.predict_proba(testDataScaled)
    
    return predictions, probabilities

def evaluateModel(predictions, actualLabels):
    if predictions is None or len(predictions) == 0:
        return {}
    
    accuracy = accuracy_score(actualLabels, predictions)
    precision = precision_score(actualLabels, predictions, zero_division=0)
    recall = recall_score(actualLabels, predictions, zero_division=0)
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall
    }
