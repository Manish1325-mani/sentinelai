import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, AreaChart, Area } from 'recharts';
import './Dashboard.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const Dashboard = ({ incidents }) => {
  const [timelineData, setTimelineData] = useState([]);

  useEffect(() => {
    fetchTimeline();
  }, [incidents]);

  const fetchTimeline = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/timeline?hours=24`);
      setTimelineData(response.data.timeline);
    } catch (error) {
      console.error('Error fetching timeline:', error);
    }
  };

  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      return (
        <div className="custom-tooltip">
          <p className="label">{label}</p>
          {payload.map((entry, index) => (
            <p key={index} style={{ color: entry.color }}>
              {entry.name}: {entry.value}
            </p>
          ))}
        </div>
      );
    }
    return null;
  };

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h2>📈 Incident Timeline (24h)</h2>
        <div className="legend-items">
          <span className="legend-item critical">Critical</span>
          <span className="legend-item high">High</span>
          <span className="legend-item medium">Medium</span>
          <span className="legend-item low">Low</span>
        </div>
      </div>
      
      <div className="chart-container">
        {timelineData.length > 0 ? (
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={timelineData}>
              <defs>
                <linearGradient id="colorCritical" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#ff4757" stopOpacity={0.8}/>
                  <stop offset="95%" stopColor="#ff4757" stopOpacity={0}/>
                </linearGradient>
                <linearGradient id="colorHigh" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#ff6348" stopOpacity={0.8}/>
                  <stop offset="95%" stopColor="#ff6348" stopOpacity={0}/>
                </linearGradient>
                <linearGradient id="colorMedium" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#ffa502" stopOpacity={0.8}/>
                  <stop offset="95%" stopColor="#ffa502" stopOpacity={0}/>
                </linearGradient>
                <linearGradient id="colorLow" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor="#26de81" stopOpacity={0.8}/>
                  <stop offset="95%" stopColor="#26de81" stopOpacity={0}/>
                </linearGradient>
              </defs>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(100, 255, 218, 0.1)" />
              <XAxis 
                dataKey="timestamp" 
                stroke="#8892b0"
                tick={{ fill: '#8892b0', fontSize: 12 }}
              />
              <YAxis 
                stroke="#8892b0"
                tick={{ fill: '#8892b0', fontSize: 12 }}
              />
              <Tooltip content={<CustomTooltip />} />
              <Area 
                type="monotone" 
                dataKey="critical" 
                stackId="1"
                stroke="#ff4757" 
                fillOpacity={1}
                fill="url(#colorCritical)" 
              />
              <Area 
                type="monotone" 
                dataKey="high" 
                stackId="1"
                stroke="#ff6348" 
                fillOpacity={1}
                fill="url(#colorHigh)" 
              />
              <Area 
                type="monotone" 
                dataKey="medium" 
                stackId="1"
                stroke="#ffa502" 
                fillOpacity={1}
                fill="url(#colorMedium)" 
              />
              <Area 
                type="monotone" 
                dataKey="low" 
                stackId="1"
                stroke="#26de81" 
                fillOpacity={1}
                fill="url(#colorLow)" 
              />
            </AreaChart>
          </ResponsiveContainer>
        ) : (
          <div className="no-data">
            <p>No incident data available</p>
            <p className="hint">Run a simulation to generate incidents</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default Dashboard;
