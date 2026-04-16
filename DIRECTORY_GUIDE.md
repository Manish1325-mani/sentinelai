# 📂 What's in Your SentinelAI Directory - Complete Guide

## 🗂️ Directory Structure Overview

```
C:\Users\manis\OneDrive\Desktop\sentinelAI\
│
├── 📁 backend/              ← Python backend code (13 files)
├── 📁 frontend/             ← React dashboard code (11 files)
├── 📁 ml_models/            ← Trained ML models stored here
├── 📁 data/                 ← Data storage (logs, exports)
├── 📁 logs/                 ← Application logs
│
├── 📄 Documentation Files (9 guides)
├── 🐳 docker-compose.yml    ← Runs everything together
└── ⚡ Scripts (4 quick-start files)
```

---

## 📁 FOLDER 1: backend/ (The Brain)

**What it does:** This is the Python backend that detects threats

### Key Files:

#### 1. **main.py** (The Main Application)
- **What:** FastAPI web server
- **Does:** 
  - Provides API endpoints (http://localhost:8000)
  - Handles WebSocket connections for real-time updates
  - Coordinates all other components
- **How to see it:** Open http://localhost:8000/docs

#### 2. **ml_detector.py** (The Detective)
- **What:** Machine Learning threat detector
- **Does:**
  - Uses Isolation Forest to find unusual patterns
  - Uses Random Forest to classify threats
  - Analyzes 20+ features per event
- **Example:** Detects "15 connections at 30-second intervals = C2 Beacon"

#### 3. **correlation_engine.py** (The Connector)
- **What:** Connects events across different systems
- **Does:**
  - Groups events by source IP
  - Finds patterns across network + endpoint + application
  - Escalates severity when multiple layers involved
- **Example:** "Failed login (network) + New process (endpoint) = Brute Force Attack"

#### 4. **llm_explainer.py** (The Translator)
- **What:** AI that explains threats in plain English
- **Does:**
  - Sends incident data to Claude AI
  - Gets back human-readable explanation
  - Creates step-by-step remediation plan
- **Example:** Instead of "Anomaly score: 0.87", you get "Detected automated beacon behavior with 30-second intervals"

#### 5. **log_generator.py** (The Simulator)
- **What:** Creates fake attack scenarios for testing
- **Does:**
  - Generates realistic network/endpoint/application logs
  - Simulates 4 types of attacks
  - Used when you click simulation buttons
- **Example:** Creates 20 failed login attempts when you click "Brute Force"

#### 6. **pipeline.py** (The Assembly Line)
- **What:** Processes events through all stages
- **Does:**
  - Stage 1: Normalize raw logs
  - Stage 2: Detect threats with ML
  - Stage 3: Correlate across layers
  - Stage 4: Generate explanations
- **Flow:** Raw Event → Normalize → Detect → Correlate → Explain → Dashboard

#### 7. **redis_queue.py** (The Traffic Controller)
- **What:** Manages event queues
- **Does:**
  - Stores events temporarily in Redis
  - Ensures events are processed in order
  - Handles 500+ events per second
- **Why:** Prevents system overload

#### 8. **database.py** (The Memory)
- **What:** PostgreSQL database models
- **Does:**
  - Stores all events permanently
  - Stores all incidents
  - Allows searching historical data
- **Tables:** 
  - `events` - Every security event
  - `incidents` - Detected threats

#### 9. **schemas.py** (The Validator)
- **What:** Data structure definitions
- **Does:**
  - Ensures data is in correct format
  - Validates all inputs
  - Prevents bad data from breaking system

#### 10. **config.py** (The Settings)
- **What:** Configuration file
- **Does:**
  - Stores API keys
  - Sets thresholds (how sensitive detection is)
  - Configures time windows
- **Edit this:** To change detection sensitivity

#### 11. **requirements.txt** (The Shopping List)
- **What:** List of Python libraries needed
- **Contains:** FastAPI, scikit-learn, Redis, PostgreSQL, etc.
- **Used by:** Docker to install everything

#### 12. **.env** (The Secrets) ⚠️ IMPORTANT
- **What:** Your private configuration
- **Contains:** 
  - `ANTHROPIC_API_KEY=your_key_here` ← ADD THIS!
  - Database passwords
  - Redis URLs
- **How to edit:** `notepad backend\.env`

#### 13. **Dockerfile** (The Recipe)
- **What:** Instructions to build backend container
- **Does:** Tells Docker how to set up Python environment

---

## 📁 FOLDER 2: frontend/ (The Dashboard)

**What it does:** The visual interface you see in your browser

### Structure:

```
frontend/
├── src/
│   ├── components/          ← Dashboard pieces
│   │   ├── Dashboard.js     ← Timeline chart
│   │   ├── StatsPanel.js    ← Statistics at top
│   │   ├── IncidentList.js  ← List of threats
│   │   ├── IncidentDetail.js← Detailed threat view
│   │   └── SimulationPanel.js← Attack buttons
│   ├── App.js               ← Main application
│   └── index.js             ← Entry point
├── public/
│   └── index.html           ← HTML template
└── package.json             ← JavaScript libraries list
```

### Key Components:

#### **Dashboard.js** - The Timeline Chart
- Shows 24-hour incident history
- Color-coded by severity (red=critical, orange=high, etc.)
- Updates in real-time

#### **StatsPanel.js** - The Statistics
- Total incidents count
- Breakdown by severity
- Breakdown by threat type
- Events processed

#### **IncidentList.js** - The Threat Feed
- Shows all detected threats
- Filter by severity (All, Critical, High)
- Click to see details
- Updates live via WebSocket

#### **IncidentDetail.js** - The Analysis View
- Full incident information
- AI-generated narrative
- MITRE ATT&CK mapping
- Remediation steps

#### **SimulationPanel.js** - The Control Panel
- 5 attack simulation buttons
- Train Models button
- Clear Data button
- System information

---

## 📁 FOLDER 3: ml_models/ (The Trained Brains)

**What's inside:**
- `threat_detector.pkl` - Trained ML model (created when you click "Train Models")

**What it does:**
- Stores the trained Isolation Forest and Random Forest models
- Loaded by backend when it starts
- Updated when you retrain

**Size:** ~5-10 MB

---

## 📁 FOLDER 4: data/ (Storage)

**What's inside:**
- Currently empty (just .gitkeep placeholder)

**What it's for:**
- Store exported incident reports
- Store log files
- Store analysis results

---

## 📁 FOLDER 5: logs/ (Application Logs)

**What's inside:**
- Currently empty (just .gitkeep placeholder)

**What it's for:**
- Application error logs
- Debug information
- Audit trails

---

## 📄 DOCUMENTATION FILES (Your Guides)

### 1. **SIMPLE_GUIDE.md** ⭐ START HERE!
- **Read this first!**
- 5-step quick start
- 3-minute demo script
- Simple explanations
- Emergency troubleshooting

### 2. **DEMO_GUIDE.md** 
- Full presentation guide
- Detailed demo script (5 minutes)
- Q&A preparation
- Technical deep dive
- Practice scripts

### 3. **SETUP.md**
- Complete setup instructions
- Manual setup (without Docker)
- Docker setup
- Configuration details
- Troubleshooting

### 4. **ARCHITECTURE.md**
- How the system works
- Component descriptions
- Data flow diagrams
- Performance metrics
- Scalability info

### 5. **PROJECT_SUMMARY.md**
- Feature highlights
- What makes it special
- Use cases
- Technology stack

### 6. **TESTING.md**
- How to test everything
- Validation procedures
- Performance benchmarks
- Troubleshooting guide

### 7. **GET_STARTED.md**
- Quick overview
- What you built
- How to use it
- Next steps

### 8. **PROJECT_COMPLETE.md**
- Project completion summary
- Statistics
- Checklist

### 9. **README.md**
- Project overview
- Quick start
- Features list

---

## 🐳 docker-compose.yml (The Orchestrator)

**What it does:** Runs all 4 services together

**Services it manages:**
1. **PostgreSQL** (Database) - Port 5432
2. **Redis** (Queue) - Port 6379
3. **Backend** (Python API) - Port 8000
4. **Frontend** (React Dashboard) - Port 3000

**How to use:**
```powershell
# Start everything
docker-compose up -d

# Stop everything
docker-compose down

# View logs
docker-compose logs -f

# Restart one service
docker-compose restart backend
```

---

## ⚡ SCRIPTS (Quick Start Files)

### 1. **start.ps1** (PowerShell Start Script)
**What:** Starts everything automatically
**Run:** `.\start.ps1`
**Does:**
- Checks Docker is running
- Checks .env file exists
- Builds containers
- Starts all services
- Opens dashboard in browser

### 2. **verify.ps1** (Verification Script)
**What:** Checks all files are present
**Run:** `.\verify.ps1`
**Does:**
- Lists all files
- Shows ✅ for present files
- Shows ❌ for missing files

### 3. **start.bat** (Command Prompt Version)
**What:** Same as start.ps1 but for CMD
**Run:** `start.bat`

### 4. **verify.bat** (Command Prompt Version)
**What:** Same as verify.ps1 but for CMD
**Run:** `verify.bat`

---

## 🎯 HOW TO OPERATE - Step by Step

### STEP 1: Open PowerShell in Project Folder

```powershell
cd C:\Users\manis\OneDrive\Desktop\sentinelAI
```

### STEP 2: Check Everything is There

```powershell
.\verify.ps1
```

You should see all green ✅ checkmarks.

### STEP 3: Add Your API Key (ONE TIME ONLY)

```powershell
# Open the config file
notepad backend\.env
```

**Add this line:**
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

**Get your key from:** https://console.anthropic.com/

**Save and close notepad**

### STEP 4: Start Everything

```powershell
.\start.ps1
```

**Wait 30 seconds** for everything to start.

### STEP 5: Open Dashboard

Your browser should open automatically to: http://localhost:3000

Or manually open: `start http://localhost:3000`

### STEP 6: Train the AI Models

1. Look at the right side panel
2. Click the **"Train Models"** button
3. Wait 15 seconds
4. You'll see "Models trained successfully!"

### STEP 7: Simulate an Attack

1. In the right panel, click any attack button:
   - **C2 Beacon** ← Best for demo!
   - Brute Force Attack
   - Lateral Movement
   - Data Exfiltration
   - Mixed Traffic

2. Wait 5-10 seconds

3. Watch the dashboard:
   - Numbers increase in stats panel
   - Timeline chart fills with colors
   - Incidents appear in the list

### STEP 8: View Incident Details

1. Click on any incident in the list (preferably a "Critical" one)
2. Read the AI-generated explanation
3. See the MITRE ATT&CK mapping
4. Review the remediation steps

### STEP 9: Try Other Features

**Filter incidents:**
- Click "All", "Critical", or "High" buttons

**View timeline:**
- Hover over the chart to see details

**Run multiple simulations:**
- Click different attack buttons
- Watch how incidents accumulate

**Clear data:**
- Click "Clear All Data" button (bottom right)
- Confirm to reset everything

---

## 🔍 HOW TO CHECK IF IT'S WORKING

### Check 1: Are Services Running?

```powershell
docker-compose ps
```

**You should see 4 services:**
- ✅ sentinelai-postgres (Up)
- ✅ sentinelai-redis (Up)
- ✅ sentinelai-backend (Up)
- ✅ sentinelai-frontend (Up)

### Check 2: Is Backend Working?

Open: http://localhost:8000

**You should see:**
```json
{
  "status": "online",
  "service": "SentinelAI",
  "version": "1.0.0"
}
```

### Check 3: Is Frontend Working?

Open: http://localhost:3000

**You should see:**
- SentinelAI header
- Green "Live" indicator (top right)
- Stats panel with numbers
- Empty timeline chart
- Empty incident list
- Simulation buttons (right side)

### Check 4: Is WebSocket Connected?

Look at top right corner of dashboard.

**You should see:**
- 🟢 Green dot + "Live" = ✅ Connected
- 🔴 Red dot + "Disconnected" = ❌ Problem

---

## 🛠️ COMMON OPERATIONS

### Operation 1: View Logs

**See what's happening:**
```powershell
docker-compose logs -f backend
```

Press `Ctrl+C` to stop viewing.

### Operation 2: Restart a Service

**If something isn't working:**
```powershell
docker-compose restart backend
```

### Operation 3: Stop Everything

**When you're done:**
```powershell
docker-compose down
```

### Operation 4: Start Again Later

**Next time you want to use it:**
```powershell
docker-compose up -d
```

### Operation 5: Clear All Data

**Start fresh:**
```powershell
curl -X POST http://localhost:8000/api/clear
```

Or click "Clear All Data" button in dashboard.

### Operation 6: Check System Stats

**See statistics:**
```powershell
curl http://localhost:8000/api/stats
```

Or look at the stats panel in dashboard.

### Operation 7: Export Incidents

**Get incident data:**
```powershell
curl http://localhost:8000/api/incidents > incidents.json
```

---

## 📊 WHAT EACH PART DOES (Simple Explanation)

### Backend (Python)
**Job:** The brain that detects threats
**Like:** A security guard watching cameras

### Frontend (React)
**Job:** The dashboard you see
**Like:** The security monitor screen

### PostgreSQL (Database)
**Job:** Remembers everything
**Like:** The security log book

### Redis (Queue)
**Job:** Manages incoming events
**Like:** The inbox for security alerts

### ML Models
**Job:** Learn what's normal vs suspicious
**Like:** Experience that helps spot threats

### Docker
**Job:** Runs everything together
**Like:** The building that houses the security office

---

## 🎓 LEARNING PATH

### Day 1: Basic Operation
1. ✅ Start the system
2. ✅ Train models
3. ✅ Run simulations
4. ✅ View incidents

### Day 2: Understanding
1. Read SIMPLE_GUIDE.md
2. Read ARCHITECTURE.md
3. Understand data flow
4. Learn about ML detection

### Day 3: Customization
1. Edit config.py (change thresholds)
2. Modify detection rules
3. Add new threat types
4. Customize dashboard

### Day 4: Presentation
1. Read DEMO_GUIDE.md
2. Practice demo script
3. Prepare Q&A answers
4. Present to others!

---

## 🆘 TROUBLESHOOTING

### Problem: "Docker is not running"
**Solution:** Open Docker Desktop and wait for it to start

### Problem: "Port already in use"
**Solution:** 
```powershell
# Stop other services using these ports
docker-compose down
```

### Problem: "Can't connect to database"
**Solution:**
```powershell
# Restart database
docker-compose restart postgres
```

### Problem: "No incidents appearing"
**Solution:**
1. Train models first
2. Check WebSocket is connected (green dot)
3. Check backend logs: `docker-compose logs backend`

### Problem: "Train Models fails"
**Solution:**
```powershell
# Restart backend
docker-compose restart backend
# Wait 10 seconds, try again
```

---

## 📞 QUICK REFERENCE

| What You Want | Command |
|---------------|---------|
| Start everything | `.\start.ps1` |
| Stop everything | `docker-compose down` |
| View logs | `docker-compose logs -f` |
| Restart backend | `docker-compose restart backend` |
| Open dashboard | `start http://localhost:3000` |
| Check status | `docker-compose ps` |
| Clear data | Click "Clear All Data" button |

---

## 🎯 SUMMARY

**You have a complete threat detection system with:**

✅ 40+ files organized in 5 folders
✅ Python backend (13 files)
✅ React frontend (11 files)
✅ 9 documentation guides
✅ 4 quick-start scripts
✅ Docker setup for easy deployment

**To operate it:**
1. Run `.\start.ps1`
2. Train models
3. Click simulation buttons
4. View detected threats

**That's it! You're ready to use and demo SentinelAI! 🚀**
