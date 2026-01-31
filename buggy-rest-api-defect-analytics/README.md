# Buggy REST API Defect Analytics

A system that automatically detects bugs in a REST API, analyzes them, and displays insights through an interactive dashboard.

## Overview

This project simulates API testing, generates bug reports, and provides real-time analytics on code quality. It helps identify which modules are most problematic and predicts risk areas using machine learning.

## Tech Stack

**Backend:**
- Python 3.11
- FastAPI (REST API framework)
- Pandas (data processing)
- Scikit-learn (machine learning)
- Uvicorn (ASGI server)

**Frontend:**
- HTML5
- CSS3
- JavaScript (vanilla)

**Data Storage:**
- CSV files

## Project Structure

```
buggy-rest-api-defect-analytics/
├── backend/
│   ├── api/
│   │   ├── mainApi.py           # Main FastAPI application
│   │   ├── analyticsApi.py      # Analytics endpoints
│   │   ├── authApi.py           # Auth module endpoints
│   │   ├── userApi.py           # User module endpoints
│   │   └── paymentApi.py        # Payment module endpoints
│   ├── analytics/
│   │   ├── loadData.py          # Data loading and cleaning
│   │   ├── bugAnalysis.py       # Bug analysis functions
│   │   ├── riskMetrics.py       # Risk calculation
│   │   └── defectPrediction.py  # ML model training
│   ├── outputs/defects/
│   │   └── defects.csv          # Bug data storage
│   └── runAnalytics.py          # Test runner that generates bugs
└── frontend/
    ├── index.html               # Dashboard UI
    ├── script.js                # Frontend logic
    └── style.css                # Styling
```

## Features

### Analytics Dashboard
- Total defect count
- Critical issues count
- High-risk modules identification
- Model accuracy metrics

### Data Visualization
- Defects by module (bar chart)
- Severity distribution (pie chart)
- Bug types breakdown (bar chart)
- High-risk modules with risk scores

### ML Model Evaluation
- Accuracy percentage
- Precision percentage
- Recall percentage
- Training status

### Data Management
- Real-time data refresh
- CSV export functionality
- Backend connection status indicator

## Getting Started

### Prerequisites
- Python 3.11+
- pip (Python package manager)

### Installation

1. Navigate to the backend directory:
```bash
cd buggy-rest-api-defect-analytics/backend
```

2. Install dependencies:
```bash
pip install fastapi uvicorn pandas scikit-learn
```

## Running the Application

You need three terminal windows:

### Terminal 1: Start Backend Server
```bash
cd buggy-rest-api-defect-analytics/backend
python -m uvicorn api.mainApi:app --reload
```

The backend will start on `http://localhost:8000`

Features:
- Continuous operation
- Hot-reload on code changes
- Exposes all analytics through REST endpoints

### Terminal 2: Open Frontend Dashboard
```bash
cd buggy-rest-api-defect-analytics/frontend
start index.html
```

The dashboard opens in your default browser and displays:
- Backend connection status
- All analytics and charts
- Refresh and export buttons

### Terminal 3: Generate Bug Data (Optional)
```bash
cd buggy-rest-api-defect-analytics/backend
python runAnalytics.py
```

This generates test bugs and saves them to the CSV file. After running, click "Refresh Data" in the frontend to see updated analytics.

## API Endpoints

The backend exposes the following endpoints:

- `GET /health` - Health check
- `GET /api/analytics/summary` - Summary statistics
- `GET /api/analytics/bugsByModule` - Bugs grouped by module
- `GET /api/analytics/bugsByType` - Bugs grouped by type
- `GET /api/analytics/bySeverity` - Bugs grouped by severity
- `GET /api/analytics/riskMetrics` - Risk analysis per module
- `GET /api/analytics/modelEvaluation` - ML model metrics
- `GET /api/analytics/report` - Complete analytics report
- `GET /api/defects` - Raw defect data

## How It Works

### Data Flow

1. Backend server starts and waits for requests
2. Frontend loads and connects to backend
3. Frontend requests analytics data via `/api/analytics/report`
4. Backend reads defects from CSV file
5. Backend processes and analyzes the data
6. Backend returns formatted JSON response
7. Frontend displays data in charts and tables

### Bug Generation

When you run `runAnalytics.py`:
1. Simulates API calls to different modules (auth, user, payment)
2. Randomly generates bugs with realistic properties
3. Assigns severity levels (Critical, Major, Minor)
4. Records bug type (validation, timeout, etc.)
5. Saves all data to `defects.csv`

### Analytics Processing

The backend:
1. Loads bug data from CSV
2. Cleans and validates the data
3. Calculates statistics (counts, averages)
4. Identifies high-risk modules
5. Trains ML model for risk prediction
6. Returns formatted analytics

## Dashboard Features

### Statistics Cards
Display key metrics at a glance:
- Total number of defects
- Count of critical issues
- Number of high-risk modules
- Model accuracy percentage

### Charts
Visual representations of bug data:
- Module chart shows bug distribution across code modules
- Severity chart shows proportion of critical, major, and minor bugs
- Type chart shows different bug categories

### Risk Analysis
Ranked list of modules by risk:
- Risk percentage
- Bug count per module
- Average fix time
- Risk level indicator

### Data Export
Download bug data as CSV for external analysis

## Workflow Example

1. Start backend in Terminal 1
2. Open frontend in Terminal 2
3. Dashboard shows current data (if any exists)
4. Run analytics in Terminal 3 to generate new bugs
5. Click "Refresh Data" in frontend
6. Dashboard updates with new analytics
7. Review which modules have the most bugs
8. Export data if needed

## Troubleshooting

### Frontend shows "Failed to load analytics"
- Verify backend is running on port 8000
- Check browser console for error messages
- Ensure defects.csv file exists in `backend/outputs/defects/`

### Backend crashes on analytics request
- Ensure sufficient bug data exists (at least 2 records)
- Check that CSV file is properly formatted
- Review backend logs for specific error messages

### No data appears in dashboard
- Run `python runAnalytics.py` to generate test data
- Click "Refresh Data" button in frontend
- Wait a few seconds for data to load

## Development Notes

### Adding New Modules
Edit the module lists in `runAnalytics.py` to test additional API endpoints.

### Customizing Bug Generation
Modify `runAnalytics.py` to change:
- Bug types
- Severity distribution
- Module names
- Fix time ranges

### Extending Analytics
Add new endpoints in `analyticsApi.py` to calculate additional metrics.

## Performance Considerations

- Dashboard refreshes on demand (no automatic polling)
- CSV file grows with each test run
- ML model trains on each analytics request
- Suitable for small to medium datasets

## Future Enhancements

- Automatic data refresh intervals
- Historical trend analysis
- Bug prediction alerts
- Database integration instead of CSV
- Advanced filtering and search
- User authentication
- Multi-project support

## License

This project is provided as-is for educational and development purposes.
