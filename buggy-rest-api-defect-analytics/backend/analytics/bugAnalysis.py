import pandas as pd
import matplotlib.pyplot as plt

def analyzeBugCount(df):
    if df.empty:
        return pd.Series()
    return df['module'].value_counts()

def analyzeBugType(df):
    if df.empty:
        return pd.Series()
    return df['bugtype'].value_counts()

def plotBugTrends(df):
    if df.empty:
        return
    
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    
    bugByModule = df['module'].value_counts()
    axes[0, 0].bar(bugByModule.index, bugByModule.values, color='steelblue')
    axes[0, 0].set_title('Bug Count by Module')
    axes[0, 0].set_ylabel('Count')
    
    bugByType = df['bugtype'].value_counts()
    axes[0, 1].pie(bugByType.values, labels=bugByType.index, autopct='%1.1f%%')
    axes[0, 1].set_title('Bug Type Distribution')
    
    bugBySeverity = df['severity'].value_counts()
    axes[1, 0].bar(bugBySeverity.index, bugBySeverity.values, color='coral')
    axes[1, 0].set_title('Bug Severity Distribution')
    axes[1, 0].set_ylabel('Count')
    
    bugOverTime = df.groupby(df['timestamp'].dt.date).size()
    axes[1, 1].plot(bugOverTime.index, bugOverTime.values, marker='o', color='green')
    axes[1, 1].set_title('Bugs Over Time')
    axes[1, 1].set_ylabel('Count')
    
    plt.tight_layout()
    plt.savefig('outputs/visualizations/bugTrends.png', dpi=150)
    plt.close()
