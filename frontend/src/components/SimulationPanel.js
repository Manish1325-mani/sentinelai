import React, { useState } from 'react';
import './SimulationPanel.css';

const SimulationPanel = ({ onSimulate, onTrain, onClear }) => {
  const [isSimulating, setIsSimulating] = useState(false);

  const scenarios = [
    {
      id: 'brute_force',
      name: 'Brute Force Attack',
      icon: '🔓',
      description: 'Multiple failed authentication attempts',
      color: '#ff6348'
    },
    {
      id: 'c2_beacon',
      name: 'C2 Beacon',
      icon: '📡',
      description: 'Periodic command & control communication',
      color: '#ff4757'
    },
    {
      id: 'lateral_movement',
      name: 'Lateral Movement',
      icon: '🔀',
      description: 'Network traversal via SMB/RDP',
      color: '#ffa502'
    },
    {
      id: 'data_exfiltration',
      name: 'Data Exfiltration',
      icon: '📤',
      description: 'Large data transfer to external host',
      color: '#ff6348'
    },
    {
      id: 'mixed',
      name: 'Mixed Traffic',
      icon: '🎲',
      description: 'Normal traffic with random attacks',
      color: '#4fc3f7'
    }
  ];

  const handleSimulate = async (scenario) => {
    setIsSimulating(true);
    await onSimulate(scenario);
    setTimeout(() => setIsSimulating(false), 2000);
  };

  return (
    <div className="simulation-panel">
      <div className="panel-section">
        <h3>⚡ Attack Simulation</h3>
        <p className="section-description">
          Generate synthetic attack scenarios for live demonstration
        </p>
        
        <div className="scenarios-list">
          {scenarios.map((scenario) => (
            <button
              key={scenario.id}
              className="scenario-btn"
              onClick={() => handleSimulate(scenario.id)}
              disabled={isSimulating}
              style={{ borderColor: scenario.color }}
            >
              <span className="scenario-icon">{scenario.icon}</span>
              <div className="scenario-info">
                <span className="scenario-name">{scenario.name}</span>
                <span className="scenario-desc">{scenario.description}</span>
              </div>
            </button>
          ))}
        </div>
      </div>

      <div className="panel-section">
        <h3>🤖 ML Operations</h3>
        <button className="action-btn train" onClick={onTrain}>
          <span className="btn-icon">🎓</span>
          <span>Train Models</span>
        </button>
        <p className="action-hint">
          Train ML models on synthetic attack data
        </p>
      </div>

      <div className="panel-section danger">
        <h3>⚠️ Danger Zone</h3>
        <button className="action-btn clear" onClick={onClear}>
          <span className="btn-icon">🗑️</span>
          <span>Clear All Data</span>
        </button>
        <p className="action-hint">
          Remove all incidents and events from database
        </p>
      </div>

      <div className="panel-section info">
        <h3>ℹ️ System Info</h3>
        <div className="info-list">
          <div className="info-row">
            <span className="info-key">Detection Engine:</span>
            <span className="info-val">Isolation Forest + RF</span>
          </div>
          <div className="info-row">
            <span className="info-key">Correlation Window:</span>
            <span className="info-val">60 seconds</span>
          </div>
          <div className="info-row">
            <span className="info-key">LLM Provider:</span>
            <span className="info-val">Claude Sonnet</span>
          </div>
          <div className="info-row">
            <span className="info-key">Queue:</span>
            <span className="info-val">Redis Streams</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SimulationPanel;
