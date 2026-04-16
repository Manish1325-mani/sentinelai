import React, { useState, useEffect, useCallback } from 'react';
import axios from 'axios';
import './App.css';
import Dashboard from './components/Dashboard';
import IncidentList from './components/IncidentList';
import IncidentDetail from './components/IncidentDetail';
import SimulationPanel from './components/SimulationPanel';
import StatsPanel from './components/StatsPanel';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';
const WS_URL = process.env.REACT_APP_WS_URL || 'ws://localhost:8000';

function App() {
  const [incidents, setIncidents] = useState([]);
  const [selectedIncident, setSelectedIncident] = useState(null);
  const [stats, setStats] = useState(null);
  const [ws, setWs] = useState(null);
  const [isConnected, setIsConnected] = useState(false);

  // Fetch initial data
  const fetchIncidents = useCallback(async () => {
    try {
      const response = await axios.get(`${API_URL}/api/incidents?limit=100`);
      setIncidents(response.data);
    } catch (error) {
      console.error('Error fetching incidents:', error);
    }
  }, []);

  const fetchStats = useCallback(async () => {
    try {
      const response = await axios.get(`${API_URL}/api/stats`);
      setStats(response.data);
    } catch (error) {
      console.error('Error fetching stats:', error);
    }
  }, []);

  // WebSocket connection
  useEffect(() => {
    const connectWebSocket = () => {
      const websocket = new WebSocket(`${WS_URL}/ws`);

      websocket.onopen = () => {
        console.log('WebSocket connected');
        setIsConnected(true);
      };

      websocket.onmessage = (event) => {
        const message = JSON.parse(event.data);
        
        if (message.type === 'incident') {
          // Add new incident to the list
          setIncidents(prev => [message.data, ...prev]);
          // Refresh stats
          fetchStats();
        }
      };

      websocket.onclose = () => {
        console.log('WebSocket disconnected');
        setIsConnected(false);
        // Reconnect after 3 seconds
        setTimeout(connectWebSocket, 3000);
      };

      websocket.onerror = (error) => {
        console.error('WebSocket error:', error);
      };

      setWs(websocket);
    };

    connectWebSocket();

    return () => {
      if (ws) {
        ws.close();
      }
    };
  }, []);

  // Initial data fetch
  useEffect(() => {
    fetchIncidents();
    fetchStats();
    
    // Refresh stats every 10 seconds
    const interval = setInterval(fetchStats, 10000);
    
    return () => clearInterval(interval);
  }, [fetchIncidents, fetchStats]);

  const handleSimulation = async (scenario) => {
    try {
      await axios.post(`${API_URL}/api/simulate/${scenario}`);
      alert(`Simulating ${scenario} attack...`);
    } catch (error) {
      console.error('Error simulating attack:', error);
      alert('Error simulating attack');
    }
  };

  const handleTrainModels = async () => {
    try {
      await axios.post(`${API_URL}/api/train`);
      alert('Models trained successfully!');
    } catch (error) {
      console.error('Error training models:', error);
      alert('Error training models');
    }
  };

  const handleClearData = async () => {
    if (window.confirm('Are you sure you want to clear all data?')) {
      try {
        await axios.post(`${API_URL}/api/clear`);
        setIncidents([]);
        fetchStats();
        alert('Data cleared successfully');
      } catch (error) {
        console.error('Error clearing data:', error);
        alert('Error clearing data');
      }
    }
  };

  return (
    <div className="App">
      <header className="app-header">
        <div className="header-content">
          <h1>🛡️ SentinelAI</h1>
          <p className="subtitle">Context-Aware Threat Intelligence Engine</p>
        </div>
        <div className="connection-status">
          <span className={`status-indicator ${isConnected ? 'connected' : 'disconnected'}`}></span>
          <span>{isConnected ? 'Live' : 'Disconnected'}</span>
        </div>
      </header>

      <div className="app-container">
        <div className="main-content">
          <StatsPanel stats={stats} />
          
          <Dashboard incidents={incidents} />
          
          <div className="content-grid">
            <div className="incidents-section">
              <IncidentList 
                incidents={incidents} 
                onSelectIncident={setSelectedIncident}
              />
            </div>
            
            <div className="detail-section">
              {selectedIncident ? (
                <IncidentDetail 
                  incident={selectedIncident}
                  onClose={() => setSelectedIncident(null)}
                />
              ) : (
                <div className="no-selection">
                  <p>Select an incident to view details</p>
                </div>
              )}
            </div>
          </div>
        </div>

        <aside className="sidebar">
          <SimulationPanel 
            onSimulate={handleSimulation}
            onTrain={handleTrainModels}
            onClear={handleClearData}
          />
        </aside>
      </div>
    </div>
  );
}

export default App;
