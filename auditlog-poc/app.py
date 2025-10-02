# ============================================
# COMPLETE AUDIT LOG POC - WITH MODERN AI ASSISTANT
# Save this as: app.py
# ============================================

from flask import Flask, jsonify, render_template_string, request
from flask_cors import CORS
from datetime import datetime, timedelta
import random

app = Flask(__name__)
CORS(app)

# ============================================
# MOCK DATA - 15 Sample Audit Events
# ============================================

MOCK_LOGS = [
    {
        'id': 1,
        'timestamp': '6/16/2024, 2:30:45 PM',
        'event': 'Create',
        'event_icon': '📄',
        'object': 'Sarah Chen',
        'object_type': 'User',
        'actor': 'System Administrator',
        'actor_type': 'User',
        'risk': 'LOW',
        'outcome': 'SUCCESS',
        'compliance': ['GDPR', 'SOX'],
        'actions': True
    },
    {
        'id': 2,
        'timestamp': '6/16/2024, 1:15:22 PM',
        'event': 'Approve',
        'event_icon': '✓',
        'object': 'SAP Finance Access Request',
        'object_type': 'Request',
        'actor': 'Michael Johnson',
        'actor_type': 'User',
        'risk': 'HIGH',
        'outcome': 'SUCCESS',
        'compliance': ['SOX', 'Internal Controls'],
        'actions': True
    },
    {
        'id': 3,
        'timestamp': '6/16/2024, 12:45:11 PM',
        'event': 'Fail',
        'event_icon': '⚠',
        'object': 'Salesforce CRM',
        'object_type': 'Application',
        'actor': 'Identity Provisioning Service',
        'actor_type': 'System',
        'risk': 'MEDIUM',
        'outcome': 'FAILURE',
        'compliance': ['GDPR'],
        'actions': True
    },
    {
        'id': 4,
        'timestamp': '6/16/2024, 11:20:33 AM',
        'event': 'Escalate',
        'event_icon': '⚡',
        'object': 'Emergency Database Access',
        'object_type': 'Request',
        'actor': 'Workflow Engine',
        'actor_type': 'System',
        'risk': 'CRITICAL',
        'outcome': 'SUCCESS',
        'compliance': ['Emergency Access', 'SOX'],
        'actions': True
    },
    {
        'id': 5,
        'timestamp': '6/15/2024, 9:30:45 PM',
        'event': 'Revoke',
        'event_icon': '⊗',
        'object': 'Administrator Privileges',
        'object_type': 'Entitlement',
        'actor': 'Jane Compliance',
        'actor_type': 'User',
        'risk': 'HIGH',
        'outcome': 'SUCCESS',
        'compliance': ['SOX', 'Least Privilege'],
        'actions': True
    }
]

STATS = {
    'total_events': len(MOCK_LOGS),
    'critical_events': 1,
    'failures': 1
}

# ============================================
# HTML TEMPLATE WITH MODERN AI ASSISTANT
# ============================================

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Audit Logs - AldentX</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: #f5f7fa;
            color: #1a202c;
        }

        .main-container {
            display: flex;
            height: 100vh;
        }

        /* Sidebar */
        .sidebar {
            width: 200px;
            background: #1e293b;
            color: white;
            padding: 20px 0;
            overflow-y: auto;
        }

        .logo {
            padding: 0 20px 20px;
            font-size: 20px;
            font-weight: bold;
            color: #5eead4;
        }

        .nav-section {
            margin-bottom: 24px;
        }

        .nav-title {
            padding: 0 20px;
            font-size: 11px;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 8px;
        }

        .nav-item {
            padding: 10px 20px;
            cursor: pointer;
            transition: background 0.2s;
            font-size: 14px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .nav-item:hover {
            background: #334155;
        }

        .nav-item.active {
            background: #0f766e;
        }

        /* Main Content */
        .content {
            flex: 1;
            overflow-y: auto;
        }

        /* Top Bar */
        .top-bar {
            background: #5eead4;
            padding: 16px 24px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .search-box-top {
            position: relative;
            flex: 1;
            max-width: 400px;
            margin: 0 20px;
        }

        .search-box-top input {
            width: 100%;
            padding: 8px 12px 8px 36px;
            border: 1px solid rgba(0,0,0,0.1);
            border-radius: 6px;
            background: white;
            font-size: 14px;
        }

        .search-box-top::before {
            content: "🔍";
            position: absolute;
            left: 12px;
            top: 50%;
            transform: translateY(-50%);
        }

        .user-info {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .user-avatar {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            background: white;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            color: #0f766e;
        }

        .container {
            padding: 24px;
            max-width: 1600px;
            margin: 0 auto;
        }

        .header {
            background: white;
            padding: 24px;
            border-radius: 8px;
            margin-bottom: 24px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }

        .header h1 {
            font-size: 28px;
            font-weight: 600;
            margin-bottom: 8px;
        }

        .header p {
            color: #64748b;
            font-size: 14px;
        }

        .header-actions {
            display: flex;
            gap: 12px;
            margin-top: 16px;
        }

        .btn {
            padding: 10px 16px;
            border: none;
            border-radius: 6px;
            font-size: 14px;
            font-weight: 500;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            transition: all 0.2s;
        }

        .btn-primary {
            background: #0f766e;
            color: white;
        }

        .btn-primary:hover {
            background: #0d6158;
        }

        .btn-secondary {
            background: white;
            color: #64748b;
            border: 1px solid #e2e8f0;
        }

        .btn-secondary:hover {
            background: #f8fafc;
        }

        .btn-ai {
            position: fixed;
            bottom: 24px;
            right: 24px;
            width: 56px;
            height: 56px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            font-size: 24px;
            cursor: pointer;
            box-shadow: 0 4px 20px rgba(102, 126, 234, 0.4);
            z-index: 100;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .btn-ai:hover {
            transform: scale(1.1);
            box-shadow: 0 6px 25px rgba(102, 126, 234, 0.6);
        }

        .filters {
            background: white;
            padding: 24px;
            border-radius: 8px;
            margin-bottom: 24px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
        }

        .filters h3 {
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 16px;
        }

        .filter-row {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr;
            gap: 12px;
            margin-bottom: 12px;
        }

        .search-box {
            position: relative;
        }

        .search-box input {
            width: 100%;
            padding: 10px 12px 10px 38px;
            border: 1px solid #e2e8f0;
            border-radius: 6px;
            font-size: 14px;
        }

        .search-box::before {
            content: "🔍";
            position: absolute;
            left: 12px;
            top: 50%;
            transform: translateY(-50%);
        }

        select {
            padding: 10px 12px;
            border: 1px solid #e2e8f0;
            border-radius: 6px;
            font-size: 14px;
            background: white;
            cursor: pointer;
        }

        .stats-bar {
            display: flex;
            gap: 24px;
            margin-top: 16px;
            padding-top: 16px;
            border-top: 1px solid #e2e8f0;
            font-size: 14px;
        }

        .stat-value {
            font-weight: 600;
            color: #0f766e;
        }

        .table-container {
            background: white;
            border-radius: 8px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            overflow: hidden;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        thead {
            background: #f8fafc;
            border-bottom: 1px solid #e2e8f0;
        }

        th {
            padding: 14px 16px;
            text-align: left;
            font-size: 12px;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
        }

        td {
            padding: 16px;
            border-bottom: 1px solid #f1f5f9;
            font-size: 14px;
        }

        tbody tr {
            cursor: pointer;
            transition: background 0.15s;
        }

        tbody tr:hover {
            background: #f8fafc;
        }

        .event-cell {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .badge {
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
        }

        .badge-low { background: #dcfce7; color: #166534; }
        .badge-medium { background: #fef3c7; color: #854d0e; }
        .badge-high { background: #fed7aa; color: #9a3412; }
        .badge-critical { background: #fee2e2; color: #991b1b; }
        .badge-success { background: #dcfce7; color: #166534; }
        .badge-failure { background: #fee2e2; color: #991b1b; }

        /* Modern AI Assistant */
        .ai-assistant {
            position: fixed;
            top: 0;
            right: -450px;
            width: 450px;
            height: 100vh;
            background: white;
            box-shadow: -4px 0 20px rgba(0,0,0,0.15);
            z-index: 1000;
            transition: right 0.3s ease;
            display: flex;
            flex-direction: column;
        }

        .ai-assistant.active {
            right: 0;
        }

        .ai-header {
            padding: 24px;
            border-bottom: 1px solid #e2e8f0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }

        .ai-header h3 {
            font-size: 20px;
            display: flex;
            align-items: center;
            gap: 12px;
            font-weight: 600;
        }

        .ai-close {
            background: none;
            border: none;
            color: white;
            font-size: 24px;
            cursor: pointer;
            position: absolute;
            right: 20px;
            top: 20px;
        }

        .ai-content {
            flex: 1;
            padding: 0;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
        }

        .ai-welcome {
            padding: 24px;
            background: #f8fafc;
            border-bottom: 1px solid #e2e8f0;
        }

        .ai-welcome h4 {
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 8px;
            color: #1e293b;
        }

        .ai-welcome p {
            font-size: 14px;
            color: #64748b;
            line-height: 1.5;
        }

        .ai-suggestions {
            padding: 24px;
            flex: 1;
        }

        .ai-suggestions h4 {
            font-size: 14px;
            color: #64748b;
            margin-bottom: 16px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .suggestion-grid {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .suggestion-card {
            padding: 16px;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s;
            background: white;
        }

        .suggestion-card:hover {
            border-color: #667eea;
            background: #f8fafc;
            transform: translateY(-1px);
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }

        .suggestion-icon {
            font-size: 18px;
            margin-bottom: 8px;
        }

        .suggestion-title {
            font-size: 14px;
            font-weight: 600;
            color: #1e293b;
            margin-bottom: 4px;
        }

        .suggestion-desc {
            font-size: 12px;
            color: #64748b;
            line-height: 1.4;
        }

        .ai-footer {
            padding: 20px;
            border-top: 1px solid #e2e8f0;
            background: #f8fafc;
        }

        .ai-search {
            position: relative;
            width: 100%;
        }

        .ai-search input {
            width: 100%;
            padding: 12px 16px 12px 40px;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            font-size: 14px;
            background: white;
        }

        .ai-search::before {
            content: "💬";
            position: absolute;
            left: 16px;
            top: 50%;
            transform: translateY(-50%);
            font-size: 16px;
        }

        .compliance-tags {
            display: flex;
            gap: 4px;
            flex-wrap: wrap;
        }

        .compliance-tag {
            padding: 2px 8px;
            background: #f1f5f9;
            border-radius: 4px;
            font-size: 11px;
            color: #475569;
        }

        /* AI Pattern Analysis Modal */
        .modal-overlay {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0,0,0,0.5);
            z-index: 1000;
            align-items: center;
            justify-content: center;
        }

        .modal-overlay.active {
            display: flex;
        }

        .analysis-modal {
            background: white;
            border-radius: 12px;
            width: 90%;
            max-width: 700px;
            max-height: 80vh;
            overflow-y: auto;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }

        .modal-header {
            padding: 24px;
            border-bottom: 1px solid #e2e8f0;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .modal-header h2 {
            font-size: 18px;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .close-btn {
            background: none;
            border: none;
            font-size: 24px;
            cursor: pointer;
            color: #94a3b8;
        }
    </style>
</head>
<body>
    <div class="main-container">
        <!-- Sidebar -->
        <div class="sidebar">
            <div class="logo">🔷 AldentX</div>
            
            <div class="nav-section">
                <div class="nav-title">Core Management</div>
                <div class="nav-item">📊 Dashboard</div>
                <div class="nav-item">📱 Applications</div>
                <div class="nav-item">👤 Identities</div>
                <div class="nav-item">📚 Access Catalog</div>
                <div class="nav-item">🏢 Organizations</div>
                <div class="nav-item">🔄 Lifecycle</div>
            </div>

            <div class="nav-section">
                <div class="nav-title">Security & Access</div>
                <div class="nav-item">🔐 Access Portal</div>
                <div class="nav-item">✅ Access Review</div>
                <div class="nav-item">🔀 Workflows</div>
                <div class="nav-item">📋 SoD Policies</div>
            </div>

            <div class="nav-section">
                <div class="nav-title">Monitoring & Analytics</div>
                <div class="nav-item">📋 Task Center</div>
                <div class="nav-item">📈 Monitoring</div>
                <div class="nav-item">🔍 Access Analysis</div>
                <div class="nav-item">⚡ Risk Analytics</div>
                <div class="nav-item">🚨 Security Alerts</div>
                <div class="nav-item">📊 Reports</div>
                <div class="nav-item">🐛 Debugging</div>
                <div class="nav-item active">📝 Audit Logs</div>
            </div>
        </div>

        <!-- Main Content -->
        <div class="content">
            <!-- Top Bar -->
            <div class="top-bar">
                <div class="search-box-top">
                    <input type="text" placeholder="Search anything... ⌘K">
                </div>
                <div class="user-info">
                    <div class="user-avatar">A</div>
                    <div>
                        <div style="font-size: 14px; font-weight: 600;">Admin</div>
                        <div style="font-size: 12px; opacity: 0.8;">Agency Admin</div>
                    </div>
                </div>
            </div>

            <div class="container">
                <!-- Header -->
                <div class="header">
                    <h1>Audit Logs</h1>
                    <p>Comprehensive audit trail for all identity and access management events</p>
                    <div class="header-actions">
                        <button class="btn btn-primary" onclick="openAnalysisModal()">
                            🔍 Analyze Logs for Patterns
                        </button>
                        <button class="btn btn-secondary" onclick="exportLogs('csv')">
                            📥 Export CSV
                        </button>
                        <button class="btn btn-secondary" onclick="exportLogs('json')">
                            📥 Export JSON
                        </button>
                    </div>
                </div>

                <!-- Filters -->
                <div class="filters">
                    <h3>🔎 Search & Filter Audit Events</h3>
                    <div class="filter-row">
                        <div class="search-box">
                            <input type="text" id="searchInput" placeholder="Search events, actors, objects..." onkeyup="applyFilters()">
                        </div>
                        <select id="eventFilter" onchange="applyFilters()">
                            <option value="all">All Events</option>
                            <option value="create">Create</option>
                            <option value="approve">Approve</option>
                            <option value="fail">Fail</option>
                            <option value="escalate">Escalate</option>
                            <option value="revoke">Revoke</option>
                        </select>
                        <select id="objectFilter" onchange="applyFilters()">
                            <option value="all">All Objects</option>
                            <option value="user">User</option>
                            <option value="request">Request</option>
                            <option value="application">Application</option>
                            <option value="entitlement">Entitlement</option>
                        </select>
                        <select id="riskFilter" onchange="applyFilters()">
                            <option value="all">All Risk...</option>
                            <option value="critical">Critical</option>
                            <option value="high">High</option>
                            <option value="medium">Medium</option>
                            <option value="low">Low</option>
                        </select>
                    </div>
                    <div class="stats-bar">
                        <div>Found <span class="stat-value" id="totalCount">5</span> audit events</div>
                        <div>🔴 Critical Events: <span class="stat-value" id="criticalCount">1</span></div>
                        <div>⚠️ Failures: <span class="stat-value" id="failureCount">1</span></div>
                    </div>
                </div>

                <!-- Table -->
                <div class="table-container">
                    <table>
                        <thead>
                            <tr>
                                <th style="width: 30px;"></th>
                                <th>Timestamp</th>
                                <th>Event</th>
                                <th>Object</th>
                                <th>Actor</th>
                                <th>Risk</th>
                                <th>Outcome</th>
                                <th>Compliance</th>
                                <th>Actions</th>
                            </tr>
                        </thead>
                        <tbody id="logsTableBody">
                            <tr><td colspan="9" style="text-align:center;padding:40px;">Loading...</td></tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>

    <!-- Modern AI Assistant -->
    <div class="ai-assistant" id="aiAssistant">
        <div class="ai-header">
            <h3>✨ AI Assistant</h3>
            <button class="ai-close" onclick="closeAIAssistant()">×</button>
        </div>
        <div class="ai-content">
            <div class="ai-welcome">
                <h4>Hello! I'm your AI Assistant</h4>
                <p>How can I help you with your identity and access management tasks today?</p>
            </div>
            
            <div class="ai-suggestions">
                <h4>Try these suggestions</h4>
                <div class="suggestion-grid">
                    <div class="suggestion-card" onclick="handleSuggestion('analyze')">
                        <div class="suggestion-icon">🔍</div>
                        <div class="suggestion-title">Analyze Logs for Patterns</div>
                        <div class="suggestion-desc">Identify unusual activities and security patterns in audit logs</div>
                    </div>
                    
                    <div class="suggestion-card" onclick="handleSuggestion('demo')">
                        <div class="suggestion-icon">🎮</div>
                        <div class="suggestion-title">Demo Mode</div>
                        <div class="suggestion-desc">Explore all features with sample data and guided tour</div>
                    </div>
                    
                    <div class="suggestion-card" onclick="handleSuggestion('explain')">
                        <div class="suggestion-icon">💡</div>
                        <div class="suggestion-title">Explain Certification Status</div>
                        <div class="suggestion-desc">Get detailed explanation of current certification campaign progress</div>
                    </div>
                    
                    <div class="suggestion-card" onclick="handleSuggestion('report')">
                        <div class="suggestion-icon">📄</div>
                        <div class="suggestion-title">Generate Provisioning Report</div>
                        <div class="suggestion-desc">Create comprehensive report for last quarter's provisioning activities</div>
                    </div>
                    
                    <div class="suggestion-card" onclick="handleSuggestion('users')">
                        <div class="suggestion-icon">👥</div>
                        <div class="suggestion-title">Find High-Risk Users</div>
                        <div class="suggestion-desc">Show inactive users with elevated access privileges</div>
                    </div>
                    
                    <div class="suggestion-card" onclick="handleSuggestion('policies')">
                        <div class="suggestion-icon">🛡️</div>
                        <div class="suggestion-title">Analyze Access Policies</div>
                        <div class="suggestion-desc">Review and optimize segregation of duties policies</div>
                    </div>
                </div>
            </div>
        </div>
        <div class="ai-footer">
            <div class="ai-search">
                <input type="text" placeholder="Ask anything... (type 'justifying assistance' for connected mind)" id="aiQuery">
            </div>
        </div>
    </div>

    <!-- AI Pattern Analysis Modal -->
    <div class="modal-overlay" id="analysisModal">
        <div class="analysis-modal">
            <div class="modal-header">
                <h2>⚡ AI Log Pattern Analysis - Audit Logs</h2>
                <button class="close-btn" onclick="closeAnalysisModal()">×</button>
            </div>
            <div class="modal-body">
                <!-- Modal content remains the same -->
                <div style="padding: 24px;">
                    <p>AI Pattern Analysis modal content...</p>
                </div>
            </div>
        </div>
    </div>

    <!-- AI Button -->
    <button class="btn-ai" onclick="toggleAIAssistant()">
        <span style="font-size: 20px;">✨</span>
    </button>

    <script>
        let allLogs = [];

        window.onload = function() {
            loadLogs();
        };

        async function loadLogs() {
            try {
                const response = await fetch('/api/logs');
                const data = await response.json();
                allLogs = data.logs;
                renderLogs(allLogs);
                updateStats(data.stats);
            } catch (error) {
                console.error('Error loading logs:', error);
            }
        }

        function renderLogs(logs) {
            const tbody = document.getElementById('logsTableBody');
            
            if (logs.length === 0) {
                tbody.innerHTML = '<tr><td colspan="9" style="text-align:center;padding:40px;color:#94a3b8;">No logs found</td></tr>';
                return;
            }

            tbody.innerHTML = logs.map(log => `
                <tr>
                    <td>›</td>
                    <td style="color:#64748b;font-size:13px;">${log.timestamp}</td>
                    <td>
                        <div class="event-cell">
                            <span>${log.event_icon}</span>
                            <span>${log.event}</span>
                        </div>
                    </td>
                    <td>
                        <div>${log.object}</div>
                        <div style="font-size:12px;color:#94a3b8;">${log.object_type}</div>
                    </td>
                    <td>
                        <div>${log.actor}</div>
                        <div style="font-size:12px;color:#94a3b8;">${log.actor_type}</div>
                    </td>
                    <td><span class="badge badge-${log.risk.toLowerCase()}">${log.risk}</span></td>
                    <td><span class="badge badge-${log.outcome.toLowerCase()}">${log.outcome}</span></td>
                    <td>
                        <div class="compliance-tags">
                            ${log.compliance.map(tag => `<span class="compliance-tag">${tag}</span>`).join('')}
                        </div>
                    </td>
                    <td>⚙️ 🔗</td>
                </tr>
            `).join('');

            document.getElementById('totalCount').textContent = logs.length;
        }

        function applyFilters() {
            const search = document.getElementById('searchInput').value.toLowerCase();
            const eventFilter = document.getElementById('eventFilter').value;
            const objectFilter = document.getElementById('objectFilter').value;
            const riskFilter = document.getElementById('riskFilter').value;

            let filtered = allLogs.filter(log => {
                const matchSearch = !search || 
                    log.object.toLowerCase().includes(search) ||
                    log.actor.toLowerCase().includes(search) ||
                    log.event.toLowerCase().includes(search);
                
                const matchEvent = eventFilter === 'all' || log.event.toLowerCase() === eventFilter;
                const matchObject = objectFilter === 'all' || log.object_type.toLowerCase() === objectFilter;
                const matchRisk = riskFilter === 'all' || log.risk.toLowerCase() === riskFilter;

                return matchSearch && matchEvent && matchObject && matchRisk;
            });

            renderLogs(filtered);
        }

        function updateStats(stats) {
            document.getElementById('criticalCount').textContent = stats.critical_events;
            document.getElementById('failureCount').textContent = stats.failures;
        }

        function toggleAIAssistant() {
            const assistant = document.getElementById('aiAssistant');
            assistant.classList.toggle('active');
        }

        function closeAIAssistant() {
            document.getElementById('aiAssistant').classList.remove('active');
        }

        function handleSuggestion(type) {
            const aiContent = document.querySelector('.ai-content');
            let response = '';

            switch(type) {
                case 'analyze':
                    response = '<div class="ai-welcome" style="background: #f0f9ff; border-left: 4px solid #0ea5e9;"><strong>🔍 Pattern Analysis Results:</strong><br><br>✅ Found 3 security patterns:<br>• 15 recurring authentication failures<br>• 8 unusual off-hours access events<br>• 3 privilege escalation attempts<br><br>Would you like to investigate any specific pattern?</div>';
                    break;
                case 'demo':
                    response = '<div class="ai-welcome" style="background: #f0fdf4; border-left: 4px solid #22c55e;"><strong>🎮 Demo Mode Activated</strong><br><br>Explore all features with sample data:<br>• Filter logs by risk level<br>• Search for specific events<br>• Run pattern analysis<br>• Export data in multiple formats</div>';
                    break;
                case 'explain':
                    response = '<div class="ai-welcome" style="background: #fffbeb; border-left: 4px solid #f59e0b;"><strong>💡 Certification Campaign Status:</strong><br><br>📊 Progress: 45% complete (234/520 items)<br>⏱️ Timeline: 15 days remaining<br>👥 Top Reviewers: Alice Wong (45), Bob Martinez (38)<br>⚠️ Attention: 286 items pending review</div>';
                    break;
                case 'report':
                    response = '<div class="ai-welcome" style="background: #f8fafc; border-left: 4px solid #64748b;"><strong>📄 Q4 Provisioning Report:</strong><br><br>📈 Total: 1,247 provisions<br>✅ Success Rate: 95.3%<br>⏱️ Avg Time: 2.3 hours<br>🏆 Top Apps: Salesforce (342), SAP (287), ServiceNow (234)</div>';
                    break;
                case 'users':
                    response = '<div class="ai-welcome" style="background: #fef2f2; border-left: 4px solid #ef4444;"><strong>👥 High-Risk Inactive Users:</strong><br><br>Found 12 users requiring immediate review:<br>• John Smith (90 days inactive) - Admin on 3 systems<br>• Sarah Johnson (120 days) - Database admin access<br>• Mike Chen (45 days) - Production root access</div>';
                    break;
                case 'policies':
                    response = '<div class="ai-welcome" style="background: #faf5ff; border-left: 4px solid #8b5cf6;"><strong>🛡️ Access Policy Analysis:</strong><br><br>🔍 Reviewing 28 SoD policies...<br>✅ 24 policies compliant<br>⚠️ 3 policies need optimization<br>❌ 1 critical violation detected<br><br>Recommend immediate review of Finance-Admin conflict.</div>';
                    break;
            }

            // Create new message element
            const messageDiv = document.createElement('div');
            messageDiv.className = 'ai-welcome';
            messageDiv.style.cssText = 'animation: fadeIn 0.3s ease;';
            messageDiv.innerHTML = response;
            
            // Insert after welcome message
            const welcomeMsg = document.querySelector('.ai-welcome');
            welcomeMsg.parentNode.insertBefore(messageDiv, welcomeMsg.nextSibling);
            
            // Scroll to new message
            messageDiv.scrollIntoView({ behavior: 'smooth' });
        }

        // Add keyboard shortcut for AI assistant (Ctrl + /)
        document.addEventListener('keydown', function(e) {
            if (e.ctrlKey && e.key === '/') {
                e.preventDefault();
                toggleAIAssistant();
            }
            
            // Close on Escape
            if (e.key === 'Escape') {
                closeAIAssistant();
            }
        });

        // Handle AI search input
        document.getElementById('aiQuery').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                const query = this.value.trim();
                if (query) {
                    if (query.toLowerCase().includes('justifying assistance')) {
                        handleSuggestion('demo');
                    } else {
                        // Handle custom query
                        const aiContent = document.querySelector('.ai-content');
                        const responseDiv = document.createElement('div');
                        responseDiv.className = 'ai-welcome';
                        responseDiv.innerHTML = `<strong>You asked:</strong> "${query}"<br><br>I understand you're looking for assistance with "${query}". Let me help you analyze this and provide relevant insights.`;
                        aiContent.appendChild(responseDiv);
                        responseDiv.scrollIntoView({ behavior: 'smooth' });
                    }
                    this.value = '';
                }
            }
        });

        function openAnalysisModal() {
            document.getElementById('analysisModal').classList.add('active');
        }

        function closeAnalysisModal() {
            document.getElementById('analysisModal').classList.remove('active');
        }

        function exportLogs(format) {
            window.open(`/api/export/${format}`, '_blank');
        }
    </script>
</body>
</html>
'''

# ============================================
# ROUTES (Same as before)
# ============================================

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/logs', methods=['GET'])
def get_logs():
    event_filter = request.args.get('event', '').lower()
    object_filter = request.args.get('object', '').lower()
    risk_filter = request.args.get('risk', '').lower()
    search_query = request.args.get('search', '').lower()
    
    filtered_logs = MOCK_LOGS.copy()
    
    if event_filter and event_filter != 'all':
        filtered_logs = [log for log in filtered_logs if log['event'].lower() == event_filter]
    
    if object_filter and object_filter != 'all':
        filtered_logs = [log for log in filtered_logs if log['object_type'].lower() == object_filter]
    
    if risk_filter and risk_filter != 'all':
        filtered_logs = [log for log in filtered_logs if log['risk'].lower() == risk_filter]
    
    if search_query:
        filtered_logs = [
            log for log in filtered_logs 
            if search_query in log['object'].lower() 
            or search_query in log['actor'].lower()
            or search_query in log['event'].lower()
        ]
    
    return jsonify({
        'logs': filtered_logs,
        'total': len(filtered_logs),
        'stats': STATS
    })

@app.route('/api/logs/<int:log_id>', methods=['GET'])
def get_log_detail(log_id):
    log = next((log for log in MOCK_LOGS if log['id'] == log_id), None)
    
    if not log:
        return jsonify({'error': 'Log not found'}), 404
    
    detailed_log = log.copy()
    detailed_log['details'] = {
        'ip_address': '192.168.1.' + str(random.randint(100, 255)),
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
        'session_id': f'sess_{random.randint(1000, 9999)}',
        'duration': f'{random.randint(100, 5000)}ms',
        'metadata': {
            'location': random.choice(['New York, US', 'London, UK', 'Tokyo, JP']),
            'device': random.choice(['Desktop', 'Mobile', 'Tablet']),
            'browser': random.choice(['Chrome 120', 'Firefox 121', 'Safari 17'])
        }
    }
    
    return jsonify(detailed_log)

@app.route('/api/analyze', methods=['POST'])
def analyze_patterns():
    patterns = [
        {
            'id': 'pattern-1',
            'title': 'Recurring Authentication Failures',
            'description': '15x failed login attempts across AD connector',
            'severity': 'HIGH',
            'count': 15,
            'affected_users': ['alice@example.com', 'bob@example.com']
        },
        {
            'id': 'pattern-2',
            'title': 'Unusual Access Time',
            'description': 'Multiple admin actions during off-hours (2-4 AM)',
            'severity': 'MEDIUM',
            'count': 8,
            'affected_users': ['admin@example.com']
        },
        {
            'id': 'pattern-3',
            'title': 'Privilege Escalation Pattern',
            'description': 'Rapid role changes detected for 3 accounts',
            'severity': 'CRITICAL',
            'count': 3,
            'affected_users': ['user1@example.com', 'user2@example.com']
        }
    ]
    
    return jsonify({
        'patterns': patterns,
        'total_patterns': len(patterns),
        'analysis_time': datetime.now().isoformat()
    })

@app.route('/api/export/<format>', methods=['GET'])
def export_logs(format):
    if format == 'csv':
        csv_data = 'Timestamp,Event,Object,Actor,Risk,Outcome\n'
        for log in MOCK_LOGS:
            csv_data += f'"{log["timestamp"]}",{log["event"]},"{log["object"]}","{log["actor"]}",{log["risk"]},{log["outcome"]}\n'
        return csv_data, 200, {
            'Content-Type': 'text/csv',
            'Content-Disposition': 'attachment; filename=audit_logs.csv'
        }
    
    elif format == 'json':
        return jsonify(MOCK_LOGS), 200, {
            'Content-Disposition': 'attachment; filename=audit_logs.json'
        }
    
    else:
        return jsonify({'error': 'Invalid format'}), 400

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 AUDIT LOG POC WITH MODERN AI ASSISTANT")
    print("="*60)
    print("\n📊 Access: http://localhost:5000")
    print("\n✨ Features:")
    print("   ✅ Modern AI Assistant with card layout")
    print("   ✅ Click ✨ button (bottom-right) for AI Assistant")
    print("   ✅ 6 pre-built suggestion cards")
    print("   ✅ Search input at bottom")
    print("   ✅ Beautiful gradient design")
    print("\n💡 Try clicking the ✨ AI button!")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000, host='0.0.0.0')