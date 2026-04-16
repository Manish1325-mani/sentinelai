import React, { useState } from 'react';
import './IncidentList.css';

const IncidentList = ({ incidents, onSelectIncident }) => {
  const [filter, setFilter] = useState('all');

  const getSeverityColor = (severity) => {
    const colors = {
      'Critical': '#ff4757',
      'High': '#ff6348',
      'Medium': '#ffa502',
      'Low': '#26de81'
    };
    return colors[severity] || '#8892b0';
  };

  const getThreatIcon = (category) => {
    const icons = {
      'brute_force': '🔓',
      'c2_beacon': '📡',
      'lateral_movement': '🔀',
      'data_exfiltration': '📤',
      'unknown': '❓'
    };
    return icons[category] || '⚠️';
  };

  const formatTimestamp = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit'
    });
  };

  const filteredIncidents = filter === 'all' 
    ? incidents 
    : incidents.filter(inc => inc.severity === filter);

  return (
    <div className="incident-list">
      <div className="list-header">
        <h2>🚨 Active Incidents</h2>
        <div className="filter-buttons">
          <button 
            className={filter === 'all' ? 'active' : ''} 
            onClick={() => setFilter('all')}
          >
            All
          </button>
          <button 
            className={filter === 'Critical' ? 'active critical' : ''} 
            onClick={() => setFilter('Critical')}
          >
            Critical
          </button>
          <button 
            className={filter === 'High' ? 'active high' : ''} 
            onClick={() => setFilter('High')}
          >
            High
          </button>
        </div>
      </div>

      <div className="incidents-container">
        {filteredIncidents.length === 0 ? (
          <div className="no-incidents">
            <p>No incidents found</p>
            <p className="hint">System is secure or run a simulation</p>
          </div>
        ) : (
          filteredIncidents.map((incident) => (
            <div 
              key={incident.id || incident.timestamp} 
              className="incident-card"
              onClick={() => onSelectIncident(incident)}
              style={{ borderLeftColor: getSeverityColor(incident.severity) }}
            >
              <div className="incident-header">
                <div className="incident-title">
                  <span className="threat-icon">
                    {getThreatIcon(incident.threat_category)}
                  </span>
                  <span className="threat-name">
                    {incident.threat_category.replace('_', ' ').toUpperCase()}
                  </span>
                </div>
                <span 
                  className="severity-badge"
                  style={{ 
                    background: `${getSeverityColor(incident.severity)}20`,
                    color: getSeverityColor(incident.severity),
                    borderColor: getSeverityColor(incident.severity)
                  }}
                >
                  {incident.severity}
                </span>
              </div>

              <div className="incident-details">
                <div className="detail-row">
                  <span className="detail-label">Source IP:</span>
                  <span className="detail-value">{incident.source_ip}</span>
                </div>
                <div className="detail-row">
                  <span className="detail-label">Confidence:</span>
                  <span className="detail-value confidence">
                    {(incident.confidence * 100).toFixed(0)}%
                  </span>
                </div>
                <div className="detail-row">
                  <span className="detail-label">Layers:</span>
                  <span className="detail-value">
                    {incident.layers_involved.join(', ')}
                  </span>
                </div>
                <div className="detail-row">
                  <span className="detail-label">Time:</span>
                  <span className="detail-value timestamp">
                    {formatTimestamp(incident.timestamp)}
                  </span>
                </div>
              </div>

              {incident.mitre_attack && incident.mitre_attack.length > 0 && (
                <div className="mitre-tags">
                  {incident.mitre_attack.slice(0, 2).map((technique, idx) => (
                    <span key={idx} className="mitre-tag">
                      {technique.id}
                    </span>
                  ))}
                </div>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default IncidentList;
