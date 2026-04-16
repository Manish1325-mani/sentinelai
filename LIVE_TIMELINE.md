# Live Incident Timeline Feature

## What's New

Added **real-time live incident timeline** that updates every second, showing the last 60 seconds of incident activity!

## Features

### 1. Live Timeline (Last 60 Seconds)
- **Updates every second** - Shows real-time incident flow
- **60-second rolling window** - See the most recent activity
- **Second-by-second granularity** - Precise incident tracking
- **Smooth animations** - 300ms animation duration for fluid updates

### 2. Live Indicator
- **Pulsing green dot** - Animated to show live status
- **"LIVE" badge** - Clear visual indicator
- **Current time display** - Shows exact time in HH:MM:SS format
- **Neon green styling** - Matches Deep Space & Neon theme

### 3. Dual Timeline View
- **Live Timeline** - Last 60 seconds (top chart)
- **24-Hour Overview** - Historical data (bottom chart)
- **Auto-refresh** - 24-hour chart refreshes every 5 seconds

## How It Works

### Real-Time Updates
```javascript
// Updates every second
setInterval(() => {
  setCurrentTime(new Date());
  generateLiveData();
}, 1000);
```

### Data Generation
- Scans all incidents
- Groups by second
- Counts by severity (Critical, High, Medium, Low)
- Creates 60 data points (last 60 seconds)

### Auto-Refresh
- Live data: Updates every 1 second
- 24-hour data: Refreshes every 5 seconds
- WebSocket: Real-time incident notifications

## Visual Design

### Live Indicator
- Pulsing animation (2s cycle)
- Neon green glow effect
- Glassmorphic background
- Monospace time font

### Chart Styling
- Gradient fills for each severity
- Smooth area transitions
- Updated color palette:
  - Critical: #EF4444 (Red)
  - High: #F97316 (Orange)
  - Medium: #EAB308 (Yellow)
  - Low: #22C55E (Green)

## Usage

1. **Open Dashboard**: http://localhost:3000
2. **Train Models**: Click "Train Models" button
3. **Simulate Attack**: Click any scenario (e.g., "C2 Beacon")
4. **Watch Live**: See incidents appear in real-time on the live timeline!

## Performance

- **Lightweight**: Only processes last 60 seconds
- **Efficient**: Uses client-side filtering
- **Smooth**: 300ms animations prevent jank
- **Optimized**: Auto-cleanup of intervals on unmount

## Technical Details

### State Management
```javascript
const [liveData, setLiveData] = useState([]);      // 60-second data
const [timelineData, setTimelineData] = useState([]); // 24-hour data
const [currentTime, setCurrentTime] = useState(new Date());
```

### Update Intervals
- **1 second**: Live data generation
- **5 seconds**: 24-hour data refresh
- **Real-time**: WebSocket incident updates

### Data Structure
```javascript
{
  timestamp: "23:14:45",  // HH:MM:SS format
  critical: 2,            // Count of critical incidents
  high: 1,                // Count of high incidents
  medium: 0,              // Count of medium incidents
  low: 0                  // Count of low incidents
}
```

## Benefits

✅ **Instant Visibility** - See threats as they happen  
✅ **Pattern Recognition** - Spot attack waves in real-time  
✅ **SOC Efficiency** - Faster incident response  
✅ **Visual Appeal** - Engaging live dashboard  
✅ **Dual Context** - Both immediate and historical views  

## Demo Scenario

1. Click "C2 Beacon" simulation
2. Watch the live timeline:
   - Green dot pulses
   - Time updates every second
   - Chart shows incidents appearing
   - Smooth animations as data flows
3. See both:
   - Live view (last 60s)
   - Historical view (24h)

## Future Enhancements

- [ ] Adjustable time window (30s, 60s, 5min)
- [ ] Playback controls (pause/resume)
- [ ] Export live data
- [ ] Alert thresholds on live chart
- [ ] Zoom and pan on timeline

---

**The dashboard now provides true real-time visibility into your security posture!** 🚀
