import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, AreaChart, Area, PieChart, Pie, Cell } from 'recharts';
import './Dashboard.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const Dashboard = ({ incidents }) => {
  const [timelineData, setTimelineData] = useState([]);
  const [liveData, setLiveData] = useState([]);
  const [currentTime, setCurrentTime] = useState(new Date());
  const [threatDistribution, setThreatDistribution] = useState([]);

  // Threat type colors
  const THREAT_COLORS = {
    'brute_force': '#EF4444',
    'c2_beacon': '#F97316',
    'lateral_movement': '#EAB308',
    'data_exfiltration': '#A855F7',
    'normal': '#22C55E'
  };

  const THREAT_LABELS = {
    'brute_force': 'Brute Force',
    'c2_beacon': 'C2 Beacon',
    'lateral_movement': 'Lateral Movement',
    'data_exfiltration': 'Data Exfiltration',
    'normal': 'Normal'
  };

  // Update current time every second
  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentTime(new Date());
    }, 1000);
    return () => clearInterval(timer);
  }, []);

  // Fetch timeline data when incidents change
  useEffect(() => {
    fetchTimeline();
  }, [incidents]);

  // Auto-refresh timeline every 5 seconds
  useEffect(() => {
    const refreshInterval = setInterval(() => {
      fetchTimeline();
    }, 5000);
    return () => clearInterval(refreshInterval);
  }, []);

  // Generate live data points from recent incidents
  useEffect(() => {
    generateLiveData();
    generateThreatDistribution();
  }, [incidents, currentTime]);

  const fetchTimeline = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/timeline?hours=24`);
      setTimelineData(response.data.timeline);
    } catch (error) {
      console.error('Error fetching timeline:', error);
    }
  };

  const generateLiveData = () => {
    // Get last 60 seconds of data
    const now = new Date();
    const data = [];
    
    for (let i = 59; i >= 0; i--) {
      const time = new Date(now - i * 1000);
      const timeStr = time.toLocaleTimeString('en-US', { 
        hour12: false, 
        hour: '2-digit', 
        minute: '2-digit', 
        second: '2-digit' 
      });
      
      // Count incidents in this second
      const incidentsInSecond = incidents.filter(incident => {
        const incidentTime = new Date(incident.timestamp);
        return Math.abs(incidentTime - time) < 1000;
      });
      
      const counts = {
        timestamp: timeStr,
        critical: 0,
        high: 0,
        medium: 0,
        low: 0
      };
      
      incidentsInSecond.forEach(incident => {
        const severity = incident.severity.toLowerCase();
        if (counts[severity] !== undefined) {
          counts[severity]++;
        }
      });
      
      data.push(counts);
    }
    
    setLiveData(data);
  };

  const generateThreatDistribution = () => {
    // Count incidents by threat category
    const distribution = {};
    
    incidents.forEach(incident => {
      const category = incident.threat_category || 'normal';
      distribution[category] = (distribution[category] || 0) + 1;
    });
    
    // Convert to array format for PieChart
    const data = Object.entries(distribution).map(([name, value]) => ({
      name: THREAT_LABELS[name] || name,
      value,
      category: name,
      color: THREAT_COLORS[name] || '#A0A0A0'
    }));
    
    setThreatDistribution(data);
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

  const CustomPieTooltip = ({ active, payload }) => {
    if (active && payload && payload.length) {
      const data = payload[0];
      return (
        <div className="custom-tooltip">
          <p className="label" style={{ color: data.payload.color }}>
            {data.name}
          </p>
          <p>Count: {data.value}</p>
          <p>Percentage: {((data.value / incidents.length) * 100).toFixed(1)}%</p>
        </div>
      );
    }
    return null;
  };

  const renderCustomLabel = ({ cx, cy, midAngle, innerRadius, outerRadius, percent }) => {
    const radius = innerRadius + (outerRadius - innerRadius) * 0.5;
    const x = cx + radius * Math.cos(-midAngle * Math.PI / 180);
    const y = cy + radius * Math.sin(-midAngle * Math.PI / 180);

    return (
      <text 
        x={x} 
        y={y} 
        fill="white" 
        textAnchor={x > cx ? 'start' : 'end'} 
        dominantBaseline="central"
        fontSize="14"
        fontWeight="700"
      >
        {`${(percent * 100).toFixed(0)}%`}
      </text>
    );
  };

  return (
    <div className="dashboard">
      {/* 24-Hour Overview and Threat Distribution */}
      <div className="dashboard-grid">
        <div className="dashboard-section overview-section">
          <div className="dashboard-header">
            <h2>📊 24-Hour Overview</h2>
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
                      <stop offset="5%" stopColor="#EF4444" stopOpacity={0.8}/>
                      <stop offset="95%" stopColor="#EF4444" stopOpacity={0}/>
                    </linearGradient>
                    <linearGradient id="colorHigh" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#F97316" stopOpacity={0.8}/>
                      <stop offset="95%" stopColor="#F97316" stopOpacity={0}/>
                    </linearGradient>
                    <linearGradient id="colorMedium" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#EAB308" stopOpacity={0.8}/>
                      <stop offset="95%" stopColor="#EAB308" stopOpacity={0}/>
                    </linearGradient>
                    <linearGradient id="colorLow" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="5%" stopColor="#22C55E" stopOpacity={0.8}/>
                      <stop offset="95%" stopColor="#22C55E" stopOpacity={0}/>
                    </linearGradient>
                  </defs>
                  <CartesianGrid strokeDasharray="3 3" stroke="rgba(0, 255, 157, 0.1)" />
                  <XAxis 
                    dataKey="timestamp" 
                    stroke="#A0A0A0"
                    tick={{ fill: '#A0A0A0', fontSize: 12 }}
                  />
                  <YAxis 
                    stroke="#A0A0A0"
                    tick={{ fill: '#A0A0A0', fontSize: 12 }}
                  />
                  <Tooltip content={<CustomTooltip />} />
                  <Area 
                    type="monotone" 
                    dataKey="critical" 
                    stackId="1"
                    stroke="#EF4444" 
                    fillOpacity={1}
                    fill="url(#colorCritical)" 
                  />
                  <Area 
                    type="monotone" 
                    dataKey="high" 
                    stackId="1"
                    stroke="#F97316" 
                    fillOpacity={1}
                    fill="url(#colorHigh)" 
                  />
                  <Area 
                    type="monotone" 
                    dataKey="medium" 
                    stackId="1"
                    stroke="#EAB308" 
                    fillOpacity={1}
                    fill="url(#colorMedium)" 
                  />
                  <Area 
                    type="monotone" 
                    dataKey="low" 
                    stackId="1"
                    stroke="#22C55E" 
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

        {/* Threat Distribution Doughnut */}
        <div className="dashboard-section threat-distribution">
          <div className="dashboard-header">
            <h2>🎯 Threat Distribution</h2>
            <div className="health-status">
              <span className="health-icon">❤️</span>
              <span className="health-text">Network Health</span>
            </div>
          </div>
          
          <div className="chart-container">
            {threatDistribution.length > 0 ? (
              <>
                <ResponsiveContainer width="100%" height={250}>
                  <PieChart>
                    <Pie
                      data={threatDistribution}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={renderCustomLabel}
                      outerRadius={90}
                      innerRadius={50}
                      fill="#8884d8"
                      dataKey="value"
                      animationDuration={500}
                    >
                      {threatDistribution.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={entry.color} />
                      ))}
                    </Pie>
                    <Tooltip content={<CustomPieTooltip />} />
                  </PieChart>
                </ResponsiveContainer>
                <div className="threat-legend">
                  {threatDistribution.map((entry, index) => (
                    <div key={index} className="threat-legend-item">
                      <span 
                        className="threat-legend-color" 
                        style={{ backgroundColor: entry.color }}
                      ></span>
                      <span className="threat-legend-name">{entry.name}</span>
                      <span className="threat-legend-value">{entry.value}</span>
                    </div>
                  ))}
                </div>
              </>
            ) : (
              <div className="no-data">
                <p>No threat data available</p>
                <p className="hint">Run a simulation to see distribution</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
