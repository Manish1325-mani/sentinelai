import React from 'react';
import './IncidentDetail.css';

const IncidentDetail = ({ incident, onClose }) => {
  const getSeverityColor = (severity) => {
    const colors = {
      'Critical': '#ff4757',
      'High': '#ff6348',
      'Medium': '#ffa502',
      'Low': '#26de81'
    };
    return colors[severity] || '#8892b0';
  };

  const formatTimestamp = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleString('en-US', {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit'
    });
  };

  return (
    <div className="incident-detail">
      <div className="detail-header">
        <h2>🔍 Incident Details</h2>
        <button className="close-btn" onClick={onClose}>✕</button>
      </div>

      <div className="detail-content">
        <div className="detail-section">
          <h3>Overview</h3>
          <div className="info-grid">
            <div className="info-item">
              <span className="info-label">Threat Category</span>
              <span className="info-value highlight">
                {incident.threat_category.replace('_', ' ').toUpperCase()}
              </span>
            </div>
            <div className="info-item">
              <span className="info-label">Severity</span>
              <span 
                className="info-value severity"
                style={{ color: getSeverityColor(incident.severity) }}
              >
                {incident.severity}
              </span>
            </div>
            <div className="info-item">
              <span className="info-label">Source IP</span>
              <span className="info-value">{incident.source_ip}</span>
            </div>
            <div className="info-item">
              <span className="info-label">Confidence</span>
              <span className="info-value confidence">
                {(incident.confidence * 100).toFixed(1)}%
              </span>
            </div>
            <div className="info-item">
              <span className="info-label">Timestamp</span>
              <span className="info-value timestamp">
                {formatTimestamp(incident.timestamp)}
              </span>
            </div>
            <div className="info-item">
              <span className="info-label">Status</span>
              <span className={`info-value status ${incident.status}`}>
                {incident.status.toUpperCase()}
              </span>
            </div>
          </div>
        </div>

        <div className="detail-section">
          <h3>Layers Involved</h3>
          <div className="layers-container">
            {incident.layers_involved.map((layer, idx) => (
              <span key={idx} className="layer-badge">
                {layer}
              </span>
            ))}
          </div>
        </div>

        {incident.mitre_attack && incident.mitre_attack.length > 0 && (
          <div className="detail-section">
            <h3>MITRE ATT&CK Techniques</h3>
            <div className="mitre-container">
              {incident.mitre_attack.map((technique, idx) => (
                <div key={idx} className="mitre-item">
                  <span className="mitre-id">{technique.id}</span>
                  <div className="mitre-info">
                    <span className="mitre-name">{technique.name}</span>
                    <span className="mitre-tactic">{technique.tactic}</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        <div className="detail-section">
          <h3>Narrative</h3>
          <div className="narrative-box">
            {incident.narrative || 'Generating narrative...'}
          </div>
        </div>

        <div className="detail-section">
          <h3>Remediation Steps</h3>
          <div className="remediation-box">
            {incident.remediation ? (
              <pre>{incident.remediation}</pre>
            ) : (
              'Generating remediation steps...'
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default IncidentDetail;
