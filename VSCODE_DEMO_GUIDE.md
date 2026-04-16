# SentinelAI - VS Code Demo Guide

## 🚀 Complete Guide to Run SentinelAI in VS Code

This guide will walk you through running the entire SentinelAI project in Visual Studio Code.

---

## 📋 Prerequisites

Before starting, ensure you have:

- ✅ **Visual Studio Code** installed
- ✅ **Docker Desktop** installed and running
- ✅ **Git** installed (optional, for cloning)
- ✅ **PowerShell** (comes with Windows)

---

## 🎯 Step-by-Step Instructions

### Step 1: Open Project in VS Code

1. **Open VS Code**
2. Click `File` → `Open Folder`
3. Navigate to: `C:\Users\manis\OneDrive\Desktop\sentinelAI`
4. Click `Select Folder`

### Step 2: Install Recommended Extensions (Optional)

VS Code will prompt you to install recommended extensions. Install these:

- **Docker** - For container management
- **Python** - For backend code
- **ES7+ React/Redux/React-Native snippets** - For frontend
- **Prettier** - Code formatter

Or manually install:
1. Press `Ctrl+Shift+X` to open Extensions
2. Search and install:
   - Docker
   - Python
   - ES7+ React snippets

### Step 3: Open Integrated Terminal

1. Press `` Ctrl+` `` (backtick) or
2. Click `Terminal` → `New Terminal`
3. Ensure you're in PowerShell (bottom right of terminal)

### Step 4: Verify Docker is Running

In the terminal, run:
```powershell
docker --version
docker-compose --version
```

You should see version numbers. If not, start Docker Desktop first.

### Step 5: Start the Project

**Option A: Using the Run Script (Recommended)**

In the VS Code terminal:
```powershell
.\run-project.ps1
```

This will:
- Stop any existing containers
- Build Docker images
- Start all services (PostgreSQL, Redis, Backend, Frontend)
- Wait for services to be ready
- Open the dashboard in your browser

**Option B: Manual Docker Compose**

```powershell
# Stop existing containers
docker-compose down

# Build and start services
docker-compose up -d

# Wait 15 seconds for services to start
Start-Sleep -Seconds 15
```

### Step 6: Verify Services are Running

Check running containers:
```powershell
docker-compose ps
```

You should see 4 services running:
- `sentinelai-postgres` (Database)
- `sentinelai-redis` (Queue)
- `sentinelai-backend` (API)
- `sentinelai-frontend` (Dashboard)

### Step 7: Access the Dashboard

Open your browser and go to:
```
http://localhost:3000
```

You should see the SentinelAI dashboard with "The Threat Level" theme (dark background with red accents).

---

## 🎮 Demo Walkthrough

### 1. Train the ML Models

1. Look at the **right sidebar** in the dashboard
2. Find the **"Train Models"** button
3. Click it
4. Wait 5-10 seconds
5. You'll see a success message

**What this does:** Trains the Isolation Forest and Random Forest models on synthetic attack data.

### 2. Simulate an Attack

In the right sidebar, you'll see attack scenarios:

**Option 1: C2 Beacon (Recommended for Demo)**
- Click the **"C2 Beacon"** button
- This simulates Command & Control communication
- Watch incidents appear in real-time!

**Option 2: Brute Force**
- Click **"Brute Force"**
- Simulates multiple failed login attempts

**Option 3: Lateral Movement**
- Click **"Lateral Movement"**
- Simulates attacker moving through network

**Option 4: Data Exfiltration**
- Click **"Data Exfiltration"**
- Simulates data being stolen

**Option 5: Mixed Attack**
- Click **"Mixed"**
- Simulates multiple attack types

### 3. Watch Real-Time Detection

After clicking a simulation:

1. **Stats Panel** (top) updates with incident counts
2. **24-Hour Overview** (left chart) shows incident timeline
3. **Threat Distribution** (right doughnut chart) shows attack types
4. **Incident List** (bottom left) shows detected incidents
5. **Live indicator** shows "LIVE" status with pulsing red dot

### 4. View Incident Details

1. Click on any incident in the **Incident List**
2. The **Incident Details** panel opens on the right
3. You'll see:
   - **Threat Category** (e.g., C2 Beacon)
   - **Severity** (Critical, High, Medium, Low)
   - **Confidence Score**
   - **Source IP** and **Destination IP**
   - **Timestamp**
   - **Layers Involved** (Network, Endpoint, Application)
   - **MITRE ATT&CK Techniques** (e.g., T1071.001)
   - **Narrative** (Plain-English explanation)
   - **Remediation Steps** (What to do)

### 5. Filter Incidents

In the Incident List header:
- Click **"All"** to see all incidents
- Click **"Critical"** to see only critical threats
- Click **"High"** to see only high severity

---

## 🔍 Understanding the Dashboard

### Top Section - Statistics
- **Total Incidents**: Count of all detected threats
- **Total Events**: Count of all processed events
- **Threat Categories**: Breakdown by type

### Left Chart - 24-Hour Overview
- Shows incident timeline over 24 hours
- Color-coded by severity:
  - 🔴 Red = Critical
  - 🟠 Orange = High
  - 🟡 Yellow = Medium
  - 🟢 Green = Low

### Right Chart - Threat Distribution
- Doughnut chart showing threat types
- ❤️ Network Health indicator
- Legend with counts:
  - Brute Force
  - C2 Beacon
  - Lateral Movement
  - Data Exfiltration
  - Normal

### Bottom Left - Incident List
- Real-time feed of detected incidents
- Click any incident to see details
- Filter by severity

### Bottom Right - Incident Details
- Full analysis of selected incident
- MITRE ATT&CK mapping
- Remediation guidance

---

## 🛠️ Useful VS Code Commands

### View Logs

**Backend Logs:**
```powershell
docker-compose logs -f backend
```

**Frontend Logs:**
```powershell
docker-compose logs -f frontend
```

**All Logs:**
```powershell
docker-compose logs -f
```

Press `Ctrl+C` to stop viewing logs.

### Restart Services

**Restart Frontend:**
```powershell
docker-compose restart frontend
```

**Restart Backend:**
```powershell
docker-compose restart backend
```

**Restart All:**
```powershell
docker-compose restart
```

### Stop the Project

```powershell
docker-compose down
```

### Rebuild After Code Changes

```powershell
docker-compose build
docker-compose up -d
```

---

## 🎨 Theme Information

The dashboard uses **"The Threat Level"** theme:
- **Background**: Off-Black (#121212)
- **Accent**: Crimson Red (#E63946)
- **Font**: Sora (Modern Grotesk style)
- **Style**: Command Center / SOC aesthetic
- **Effects**: Ambient red glow, scan lines, sonar pulse

---

## 📊 API Documentation

While the project is running, access the API docs:

```
http://localhost:8000/docs
```

This shows all available API endpoints with interactive testing.

---

## 🧪 Testing the System

### Test API Endpoints

```powershell
.\test-api.ps1
```

This tests:
- Health check
- Statistics endpoint
- Incidents endpoint
- Timeline endpoint

### Full System Test

```powershell
.\test-full.ps1
```

This performs:
1. Service health checks
2. Model training
3. Attack simulation
4. Incident verification

---

## 🐛 Troubleshooting

### Issue: "Docker is not running"

**Solution:**
1. Open Docker Desktop
2. Wait for it to fully start
3. Run the project again

### Issue: "Port already in use"

**Solution:**
```powershell
# Stop all containers
docker-compose down

# Check what's using the port
netstat -ano | findstr :3000
netstat -ano | findstr :8000

# Kill the process or restart your computer
```

### Issue: "Cannot connect to dashboard"

**Solution:**
1. Check if frontend is running:
   ```powershell
   docker-compose ps
   ```
2. Restart frontend:
   ```powershell
   docker-compose restart frontend
   ```
3. Wait 10 seconds and refresh browser

### Issue: "No incidents appearing"

**Solution:**
1. Train models first (click "Train Models")
2. Wait 5 seconds
3. Then simulate attack
4. Check backend logs:
   ```powershell
   docker-compose logs -f backend
   ```

### Issue: "Text is cut off or hidden"

**Solution:**
- This has been fixed in the latest version
- Restart frontend:
  ```powershell
  docker-compose restart frontend
  ```

---

## 📁 Project Structure in VS Code

```
sentinelAI/
├── backend/              # Python FastAPI backend
│   ├── main.py          # API endpoints
│   ├── ml_detector.py   # ML models
│   ├── correlation_engine.py  # Event correlation
│   └── llm_explainer.py # Claude integration
├── frontend/            # React dashboard
│   └── src/
│       ├── App.js       # Main app
│       └── components/  # Dashboard components
├── landing/             # Marketing landing page
├── docker-compose.yml   # Container orchestration
└── run-project.ps1      # Main startup script
```

---

## 🎯 Demo Script for Presentations

**5-Minute Demo:**

1. **Introduction (30 seconds)**
   - "SentinelAI detects sophisticated threats using ML and LLM explainability"

2. **Show Dashboard (30 seconds)**
   - Point out the clean interface
   - Explain the red theme = security/threat focus

3. **Train Models (30 seconds)**
   - Click "Train Models"
   - Explain: "Training on synthetic attack patterns"

4. **Simulate Attack (1 minute)**
   - Click "C2 Beacon"
   - Watch incidents appear in real-time
   - Point out the live updates

5. **Analyze Incident (2 minutes)**
   - Click on a Critical incident
   - Show the detailed analysis
   - Read the plain-English narrative
   - Show MITRE ATT&CK mapping
   - Review remediation steps

6. **Highlight Features (1 minute)**
   - Cross-layer correlation
   - Real-time detection
   - LLM-powered explanations
   - Professional SOC interface

---

## 🔗 Quick Links

- **Dashboard**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs
- **Backend API**: http://localhost:8000
- **Landing Page**: Open `landing/index.html` in browser

---

## 💡 Tips for Best Demo Experience

1. **Use Chrome or Edge** for best performance
2. **Full screen the dashboard** (F11) for presentations
3. **Train models before demo** to save time
4. **Use C2 Beacon scenario** - most dramatic
5. **Have multiple incidents** for better visualization
6. **Zoom in if needed** (Ctrl + Plus)

---

## 🎓 Learning Resources

- **ARCHITECTURE.md** - Technical architecture details
- **PROJECT_SUMMARY.md** - Feature overview
- **TESTING.md** - Testing guide
- **LINKEDIN_POST.md** - Project highlights

---

## 📞 Support

If you encounter issues:

1. Check logs: `docker-compose logs -f`
2. Restart services: `docker-compose restart`
3. Rebuild: `docker-compose build && docker-compose up -d`
4. Full reset: `docker-compose down && docker-compose up -d`

---

## ✅ Success Checklist

- [ ] Docker Desktop is running
- [ ] VS Code is open with project folder
- [ ] Terminal is open in VS Code
- [ ] Ran `.\run-project.ps1`
- [ ] Dashboard opens at http://localhost:3000
- [ ] Clicked "Train Models"
- [ ] Simulated an attack
- [ ] Incidents appear in dashboard
- [ ] Can view incident details

---

**🎉 You're ready to demo SentinelAI!**

The project showcases:
- ✅ Real-time threat detection
- ✅ ML-powered anomaly detection
- ✅ Cross-layer correlation
- ✅ LLM explainability
- ✅ Professional SOC interface
- ✅ MITRE ATT&CK mapping

**Built with:** Python, FastAPI, React, Docker, scikit-learn, Claude Sonnet
