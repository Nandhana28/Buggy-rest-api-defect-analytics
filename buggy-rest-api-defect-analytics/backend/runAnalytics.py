import subprocess
from analytics.loadData import loadDefectData, cleanDefectData
from analytics.bugAnalysis import analyzeBugCount, analyzeBugType, plotBugTrends
from analytics.riskMetrics import identifyHighRiskModules
from analytics.defectPrediction import prepareTrainingData, trainModel, predictRisk, evaluateModel
from defectData.defectLogger import initDefectFile

def runTests():
    print("\nRunning Automated Tests...")
    result = subprocess.run(
        ["python", "-m", "pytest", "tests/testAuthApi.py", "tests/testUserApi.py", 
         "tests/testPaymentApi.py", "tests/testReportApi.py", "-v"],
        capture_output=True,
        text=True
    )
    print(result.stdout)
    return result.returncode

def runAnalytics():
    print("\nLoading Defect Data...")
    df = loadDefectData("outputs/defects/defects.csv")
    
    if df.empty:
        print("No defect data available. Run tests first to generate defects.")
        return
    
    print("Cleaning Data...")
    df = cleanDefectData(df)
    
    print("\nBug Analysis:")
    print("By Module:", analyzeBugCount(df).to_dict())
    print("By Type:", analyzeBugType(df).to_dict())
    
    print("\nGenerating Visualizations...")
    plotBugTrends(df)
    
    print("\nIdentifying High-Risk Modules...")
    riskMetrics = identifyHighRiskModules(df)
    
    return df, riskMetrics

def runPrediction(df):
    print("\nTraining ML Model...")
    features, labels = prepareTrainingData(df)
    
    if features is None or len(features) < 2:
        print("Insufficient data for model training")
        return None, None
    
    result = trainModel(features, labels)
    
    if result is None:
        print("Failed to train model")
        return None, None
    
    model, scaler = result
    
    print("Evaluating Model...")
    predictions, probabilities = predictRisk(model, scaler, features)
    metrics = evaluateModel(predictions, labels)
    
    print(f"Model Accuracy:  {metrics['accuracy']:.2%}")
    print(f"Model Precision: {metrics['precision']:.2%}")
    print(f"Model Recall:    {metrics['recall']:.2%}")
    
    return model, scaler

def main():
    print("="*60)
    print("BUGGY API DEFECT ANALYTICS SYSTEM")
    print("="*60)
    
    initDefectFile()
    
    runTests()
    
    result = runAnalytics()
    if result is None:
        return
    
    df, riskMetrics = result
    
    runPrediction(df)
    
    print("\n" + "="*60)
    print("Analysis Complete!")
    print("Outputs saved to outputs/ folder")
    print("="*60)

if __name__ == "__main__":
    main()
