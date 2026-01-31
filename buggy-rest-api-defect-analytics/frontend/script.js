const API_URL = 'http://localhost:8000';
let analyticsData = null;

async function checkBackendStatus() {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (response.ok) {
            document.getElementById('backendStatus').textContent = 'Connected';
            document.getElementById('backendStatus').classList.remove('offline');
            return true;
        }
    } catch (error) {
        document.getElementById('backendStatus').textContent = 'Offline';
        document.getElementById('backendStatus').classList.add('offline');
        return false;
    }
}

async function loadData() {
    const isConnected = await checkBackendStatus();
    
    if (!isConnected) {
        showMessage('Backend is offline', 'error');
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/analytics/report`);
        if (response.ok) {
            analyticsData = await response.json();
            updateDashboard();
            showMessage('Data refreshed from backend', 'success');
        }
    } catch (error) {
        console.error('Error loading analytics:', error);
        showMessage('Failed to load analytics', 'error');
    }
}

function updateDashboard() {
    if (!analyticsData || analyticsData.status !== 'Success') {
        showMessage('No analytics data available', 'warning');
        return;
    }
    
    updateStats();
    updateCharts();
    updateModelMetrics();
    updateRiskModules();
}

function updateStats() {
    const summary = analyticsData.summary;
    
    document.getElementById('totalDefects').textContent = summary.totalDefects || 0;
    document.getElementById('criticalCount').textContent = summary.criticalCount || 0;
    document.getElementById('highRiskCount').textContent = summary.moduleCount || 0;
    document.getElementById('accuracy').textContent = (summary.accuracy || 0) + '%';
}

function updateCharts() {
    updateModuleChart();
    updateSeverityChart();
    updateTypeChart();
}

function updateModuleChart() {
    const bugsByModule = analyticsData.bugsByModule || {};
    
    if (Object.keys(bugsByModule).length === 0) {
        document.getElementById('moduleChart').innerHTML = '<p style="color: #999;">No data</p>';
        return;
    }
    
    const maxCount = Math.max(...Object.values(bugsByModule));
    
    const html = Object.entries(bugsByModule)
        .sort((a, b) => b[1] - a[1])
        .map(([module, count]) => `
            <div class="chartBar">
                <div class="barLabel">${module}</div>
                <div class="barContainer">
                    <div class="bar" style="width: ${(count / maxCount) * 100}%"></div>
                </div>
                <div class="barValue">${count}</div>
            </div>
        `).join('');
    
    document.getElementById('moduleChart').innerHTML = html;
}

function updateSeverityChart() {
    const bySeverity = analyticsData.bySeverity || {};
    
    if (Object.keys(bySeverity).length === 0) {
        document.getElementById('severityChart').innerHTML = '<p style="color: #999;">No data</p>';
        return;
    }
    
    const colors = {
        'Critical': '#f44336',
        'Major': '#ff9800',
        'Minor': '#4CAF50'
    };
    
    const total = Object.values(bySeverity).reduce((a, b) => a + b, 0);
    
    const html = Object.entries(bySeverity)
        .map(([severity, count]) => `
            <div class="pieItem">
                <div class="pieColor" style="background: ${colors[severity] || '#999'}"></div>
                <div class="pieLabel">${severity}: ${count} (${Math.round((count/total)*100)}%)</div>
            </div>
        `).join('');
    
    document.getElementById('severityChart').innerHTML = html;
}

function updateTypeChart() {
    const bugsByType = analyticsData.bugsByType || {};
    
    if (Object.keys(bugsByType).length === 0) {
        document.getElementById('typeChart').innerHTML = '<p style="color: #999;">No data</p>';
        return;
    }
    
    const maxCount = Math.max(...Object.values(bugsByType));
    
    const html = Object.entries(bugsByType)
        .sort((a, b) => b[1] - a[1])
        .map(([type, count]) => `
            <div class="chartBar">
                <div class="barLabel">${type}</div>
                <div class="barContainer">
                    <div class="bar" style="width: ${(count / maxCount) * 100}%"></div>
                </div>
                <div class="barValue">${count}</div>
            </div>
        `).join('');
    
    document.getElementById('typeChart').innerHTML = html;
}

function updateModelMetrics() {
    const modelEval = analyticsData.modelEvaluation || {};
    
    const metricsHtml = `
        <div class="metricRow">
            <span>Accuracy:</span>
            <strong>${(modelEval.accuracy * 100).toFixed(2)}%</strong>
        </div>
        <div class="metricRow">
            <span>Precision:</span>
            <strong>${(modelEval.precision * 100).toFixed(2)}%</strong>
        </div>
        <div class="metricRow">
            <span>Recall:</span>
            <strong>${(modelEval.recall * 100).toFixed(2)}%</strong>
        </div>
        <div class="metricRow">
            <span>Status:</span>
            <strong>${modelEval.status || 'Unknown'}</strong>
        </div>
    `;
    
    document.getElementById('modelMetrics').innerHTML = metricsHtml;
}

function updateRiskModules() {
    const riskMetrics = analyticsData.riskMetrics || {};
    
    if (Object.keys(riskMetrics).length === 0) {
        document.getElementById('riskList').innerHTML = '<p style="color: #999;">No data</p>';
        return;
    }
    
    const sorted = Object.entries(riskMetrics)
        .sort((a, b) => b[1].riskScore - a[1].riskScore);
    
    const total = Object.keys(riskMetrics).length;
    
    const html = sorted.map(([module, metrics]) => {
        let riskLevel = 'low';
        if (metrics.riskScore > 7) riskLevel = 'high';
        else if (metrics.riskScore > 4) riskLevel = 'medium';
        
        const percentage = Math.round((metrics.bugCount / Object.values(riskMetrics).reduce((a, b) => a + b.bugCount, 0)) * 100);
        
        return `
            <div class="riskItem ${riskLevel}">
                <div>
                    <strong>${module}</strong>
                    <p>${metrics.bugCount} defects | Avg fix: ${metrics.avgFixTime.toFixed(1)} days</p>
                </div>
                <div class="riskScore">${percentage}%</div>
            </div>
        `;
    }).join('');
    
    document.getElementById('riskList').innerHTML = html;
}

function downloadCSV() {
    if (!analyticsData || analyticsData.status !== 'Success') {
        showMessage('No data to download', 'warning');
        return;
    }
    
    fetch(`${API_URL}/api/defects`)
        .then(response => response.json())
        .then(defects => {
            if (defects.length === 0) {
                showMessage('No defects to download', 'warning');
                return;
            }
            
            const headers = Object.keys(defects[0]);
            const csv = [headers.join(',')];
            
            defects.forEach(d => {
                csv.push(headers.map(h => d[h]).join(','));
            });
            
            const blob = new Blob([csv.join('\n')], { type: 'text/csv' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `defects_${new Date().toISOString().split('T')[0]}.csv`;
            a.click();
            
            showMessage('CSV downloaded successfully!', 'success');
        })
        .catch(error => {
            console.error('Error downloading CSV:', error);
            showMessage('Failed to download CSV', 'error');
        });
}

function showMessage(msg, type = 'info') {
    const messageDiv = document.createElement('div');
    const bgColor = type === 'error' ? '#f44336' : type === 'success' ? '#4CAF50' : type === 'warning' ? '#ff9800' : '#2196F3';
    messageDiv.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${bgColor};
        color: white;
        padding: 12px 20px;
        border-radius: 3px;
        z-index: 1000;
        font-size: 0.9em;
    `;
    messageDiv.textContent = msg;
    document.body.appendChild(messageDiv);
    
    setTimeout(() => messageDiv.remove(), 3000);
}

document.addEventListener('DOMContentLoaded', () => {
    checkBackendStatus();
    loadData();
});
