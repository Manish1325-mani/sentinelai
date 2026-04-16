import React from 'react';
import './StatsPanel.css';

const StatsPanel = ({ stats }) => {
  if (!stats) {
    return (
      <div className="stats-panel">
        <div className="loading">Loading statistics...</div>
      </div>
    );
  }

  const severityColors = {
    critical: '#ff4757',
    high: '#ff6348',
    medium: '#ffa502',
    low: '#26de81'
  };

  return (
    <div className="stats-panel">
      <div className="stats-grid">
        <div className="stat-card total">
          <div className="stat-icon">🎯</div>
          <div className="stat-content">
            <div className="stat-value">{stats.incidents.total}</div>
            <div className="stat-label">Total Incidents</div>
          </div>
        </div>

        <div className="stat-card" style={{ borderColor: severityColors.critical }}>
          <div className="stat-icon">🔴</div>
          <div className="stat-content">
            <div className="stat-value">{stats.incidents.by_severity.critical}</div>
            <div className="stat-label">Critical</div>
          </div>
        </div>

        <div className="stat-card" style={{ borderColor: severityColors.high }}>
          <div className="stat-icon">🟠</div>
          <div className="stat-content">
            <div className="stat-value">{stats.incidents.by_severity.high}</div>
            <div className="stat-label">High</div>
          </div>
        </div>

        <div className="stat-card" style={{ borderColor: severityColors.medium }}>
          <div className="stat-icon">🟡</div>
          <div className="stat-content">
            <div className="stat-value">{stats.incidents.by_severity.medium}</div>
            <div className="stat-label">Medium</div>
          </div>
        </div>

        <div className="stat-card" style={{ borderColor: severityColors.low }}>
          <div className="stat-icon">🟢</div>
          <div className="stat-content">
            <div className="stat-value">{stats.incidents.by_severity.low}</div>
            <div className="stat-label">Low</div>
          </div>
        </div>

        <div className="stat-card events">
          <div className="stat-icon">📊</div>
          <div className="stat-content">
            <div className="stat-value">{stats.events.total.toLocaleString()}</div>
            <div className="stat-label">Events Processed</div>
            <div className="stat-subtext">{stats.events.anomalous} anomalous</div>
          </div>
        </div>
      </div>

      <div className="threat-categories">
        <h3>Threat Categories</h3>
        <div className="category-grid">
          <div className="category-item">
            <span className="category-name">🔓 Brute Force</span>
            <span className="category-count">{stats.incidents.by_category.brute_force}</span>
          </div>
          <div className="category-item">
            <span className="category-name">📡 C2 Beacon</span>
            <span className="category-count">{stats.incidents.by_category.c2_beacon}</span>
          </div>
          <div className="category-item">
            <span className="category-name">🔀 Lateral Movement</span>
            <span className="category-count">{stats.incidents.by_category.lateral_movement}</span>
          </div>
          <div className="category-item">
            <span className="category-name">📤 Data Exfiltration</span>
            <span className="category-count">{stats.incidents.by_category.data_exfiltration}</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default StatsPanel;
