# 🚀 How to Run SentinelAI - Complete Guide

## ✅ Prerequisites Check

Before starting, make sure you have:

- [ ] **Windows 10/11**
- [ ] **Docker Desktop** installed and running
- [ ] **PowerShell** (comes with Windows)
- [ ] **Internet connection** (for downloading Docker images)

---

## 📋 Step-by-Step Instructions

### STEP 1: Open PowerShell

1. Press `Windows Key + X`
2. Click **"Windows PowerShell"** or **"Terminal"**
3. Navigate to the project folder:

```powershell
cd C:\Users\manis\OneDrive\Desktop\sentinelAI
```

---

### STEP 2: Start Docker Desktop

1. Open **Docker Desktop** application
2. Wait until you see "Docker Desktop is running" (green icon in system tray)
3. This may take 1-2 minutes

**Verify Docker is running:**
```powershell
docker --version
```

You should see something like: `Docker version 24.x.x`

---

### STEP 3: Configure API Key (ONE TIME ONLY)

**Option A: Using PowerShell**
```powershell
# Copy the template
Copy-Item backend\.env.example backend\.env

# Open in notepad
notepad backend\.env
```

**Option B: Using File Explorer**
1. Open folder: `C:\Users\manis\OneDrive\Desktop\sentinelAI\backend`
2. Copy `.env.example` and rename to `.env`
3. Open `.env` with Notepad

**Add your API key:**
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

**Get your key from:** https://console.anthropic.com/

**Save and close the file**

> **Note:** If you don't have an API key, the system will still work but use template-based explanations instead of AI-generated ones.

---

### STEP 4: Start the Application

**Option A: Using the Quick Start Script (RECOMMENDED)**
```powershell
.\start.ps1
```

This will:
- ✅ Check Docker is running
- ✅ Build all containers
- ✅ Start all services
- ✅ Open dashboard in browser

**Option B: Manual Start**
```powershell
# Build containers (first time only)
docker-compose build

# Start all services
docker-compose up -d
```

**Wait 30-60 seconds** for all services to start.

---

### STEP 5: Verify Everything is Running

```powershell
docker-compose ps
```

**You should see 4 services running:**
```
NAME                    STATUS
sentinelai-postgres     Up (healthy)
sentinelai-redis        Up (healthy)
sentinelai-backend      Up
sentinelai-frontend     Up
```

**If any service shows "Exited" or "Restarting":**
```powershell
# View logs to see the error
docker-compose logs [service-name]

# Example:
docker-compose logs backend
```

---

### STEP 6: Open the Dashboard

**Option A: Automatic**
The start script should open it automatically.

**Option B: Manual**
```powershell
start http://localhost:3000
```

Or open your browser and go to: **http://localhost:3000**

**You should see:**
- 🛡️ SentinelAI header
- 🟢 Green "Live" indicator (top right)
- 📊 Stats panel (showing zeros initially)
- 📈 Empty timeline chart
- 📋 Empty incident list
- ⚡ Simulation buttons (right side)

---

### STEP 7: Train the AI Models

**IMPORTANT: Do this before simulating attacks!**

1. Look at the **right side panel**
2. Find the **"Train Models"** button (under "ML Operations")
3. Click it
4. Wait **15-20 seconds**
5. You'll see: **"Models trained successfully!"**

**What this does:**
- Trains the Isolation Forest (detects unknown threats)
- Trains the Random Forest (classifies threat types)
- Creates the model file in `ml_models/threat_detector.pkl`

---

### STEP 8: Simulate an Attack

**Choose any attack scenario:**

1. **C2 Beacon** ⭐ (BEST FOR DEMO)
   - Simulates malware calling home to attacker
   - Creates periodic connections
   - Usually detected as CRITICAL

2. **Brute Force Attack**
   - Simulates password guessing attempts
   - Multiple failed logins
   - Usually detected as HIGH

3. **Lateral Movement**
   - Simulates attacker spreading through network
   - SMB/RDP connections to multiple hosts
   - Usually detected as HIGH

4. **Data Exfiltration**
   - Simulates data theft
   - Large file transfers to external server
   - Usually detected as CRITICAL

5. **Mixed Traffic**
   - Normal traffic + random attack
   - Good for testing

**Click any button and wait 5-10 seconds**

---

### STEP 9: Watch the Magic Happen! ✨

**You'll see:**

1. **Stats Panel (top)** - Numbers increase
   - Total incidents: 1, 2, 3...
   - Critical/High/Medium counts update
   - Threat categories populate

2. **Timeline Chart (middle)** - Colors appear
   - Red = Critical
   - Orange = High
   - Yellow = Medium
   - Green = Low

3. **Incident List (bottom left)** - Threats appear
   - Real-time updates via WebSocket
   - Each incident shows:
     - Threat type
     - Severity
     - Source IP
     - Confidence %
     - Layers involved

---

### STEP 10: View Incident Details

1. **Click on any incident** in the list (preferably a CRITICAL one)

2. **You'll see:**
   - **Overview**: Threat type, severity, confidence, source IP
   - **Layers Involved**: Which systems detected it (network, endpoint, application)
   - **MITRE ATT&CK**: Industry-standard threat classification
   - **Narrative**: AI-generated plain-English explanation
   - **Remediation Steps**: What to do about it

3. **Read the narrative** - This is the AI explaining:
   - WHAT happened
   - WHY it's suspicious
   - HOW confident we are
   - Whether it might be a false positive

---

## 🎯 Quick Reference Commands

### Starting & Stopping

```powershell
# Start everything
docker-compose up -d

# Stop everything
docker-compose down

# Restart a service
docker-compose restart backend

# Restart everything
docker-compose restart
```

### Viewing Logs

```powershell
# View all logs
docker-compose logs

# View specific service logs
docker-compose logs backend
docker-compose logs frontend

# Follow logs in real-time
docker-compose logs -f backend

# View last 50 lines
docker-compose logs --tail 50 backend
```

### Checking Status

```powershell
# Check which services are running
docker-compose ps

# Check Docker is running
docker info

# Check backend health
curl http://localhost:8000
```

### Testing

```powershell
# Run full API test
.\test-api.ps1

# Verify all files present
.\verify.ps1
```

### Clearing Data

```powershell
# Via API
Invoke-RestMethod -Uri "http://localhost:8000/api/clear" -Method Post

# Or click "Clear All Data" button in dashboard
```

---

## 🔄 Daily Usage Workflow

### First Time (Setup)
1. Install Docker Desktop
2. Add API key to `.env`
3. Run `.\start.ps1`
4. Train models
5. Test with simulations

### Every Time After
1. Open Docker Desktop (if not running)
2. Run `docker-compose up -d`
3. Open http://localhost:3000
4. Start using!

### When Done
```powershell
docker-compose down
```

---

## 🎬 Demo Workflow (For Presentations)

### Before Demo (5 minutes)
```powershell
# 1. Start everything
docker-compose up -d

# 2. Wait 30 seconds
Start-Sleep -Seconds 30

# 3. Open dashboard
start http://localhost:3000

# 4. Train models
# (Click button in dashboard)

# 5. Clear any old data
# (Click "Clear All Data" button)
```

### During Demo (3 minutes)
1. **Show dashboard** (30 sec)
   - "This is a Security Operations Center dashboard"
   - Point out stats, timeline, incident list

2. **Simulate attack** (30 sec)
   - "Let me simulate a C2 beacon attack"
   - Click button
   - "Watch it detect in real-time"

3. **Show detection** (1 min)
   - Point out stats updating
   - Point out timeline filling
   - Point out incidents appearing

4. **Analyze incident** (1 min)
   - Click on Critical incident
   - Read AI narrative
   - Show MITRE mapping
   - Show remediation steps

---

## 🆘 Troubleshooting

### Problem: "Docker is not running"

**Solution:**
1. Open Docker Desktop
2. Wait for it to fully start (green icon)
3. Try again

### Problem: "Port already in use"

**Solution:**
```powershell
# Stop any existing containers
docker-compose down

# Check what's using the port
netstat -ano | findstr :3000
netstat -ano | findstr :8000

# Kill the process if needed (replace PID)
taskkill /PID [process_id] /F
```

### Problem: "Cannot connect to database"

**Solution:**
```powershell
# Restart database
docker-compose restart postgres

# Wait 10 seconds
Start-Sleep -Seconds 10

# Restart backend
docker-compose restart backend
```

### Problem: "No incidents appearing"

**Solution:**
1. Check WebSocket is connected (green "Live" indicator)
2. Train models first (click "Train Models")
3. Wait 15 seconds after training
4. Try simulation again
5. Check backend logs:
   ```powershell
   docker-compose logs backend --tail 50
   ```

### Problem: "Train Models fails"

**Solution:**
```powershell
# Restart backend
docker-compose restart backend

# Wait 10 seconds
Start-Sleep -Seconds 10

# Try again
```

### Problem: "Simulation fails"

**Solution:**
```powershell
# Check backend logs
docker-compose logs backend --tail 50

# Restart backend
docker-compose restart backend

# Clear Redis
docker-compose restart redis

# Try again
```

### Problem: "Dashboard won't load"

**Solution:**
```powershell
# Check frontend is running
docker-compose ps frontend

# Restart frontend
docker-compose restart frontend

# Clear browser cache (Ctrl+Shift+Delete)

# Try different browser
```

---

## 📊 What Each Service Does

### PostgreSQL (Port 5432)
- **Job:** Stores all events and incidents permanently
- **Like:** The filing cabinet
- **Check:** `docker-compose logs postgres`

### Redis (Port 6379)
- **Job:** Queues events for processing
- **Like:** The inbox
- **Check:** `docker-compose logs redis`

### Backend (Port 8000)
- **Job:** Detects threats, correlates events, generates explanations
- **Like:** The security analyst
- **Check:** http://localhost:8000
- **Logs:** `docker-compose logs backend`

### Frontend (Port 3000)
- **Job:** Shows the dashboard
- **Like:** The monitor screen
- **Check:** http://localhost:3000
- **Logs:** `docker-compose logs frontend`

---

## 🎓 Learning Path

### Day 1: Basic Operation
- ✅ Start the system
- ✅ Train models
- ✅ Run simulations
- ✅ View incidents

### Day 2: Understanding
- ✅ Read SIMPLE_GUIDE.md
- ✅ Read DIRECTORY_GUIDE.md
- ✅ Understand data flow
- ✅ Learn about ML detection

### Day 3: Customization
- ✅ Edit config.py (change thresholds)
- ✅ Modify detection rules
- ✅ Customize dashboard

### Day 4: Presentation
- ✅ Read DEMO_GUIDE.md
- ✅ Practice demo script
- ✅ Prepare Q&A answers
- ✅ Present to others!

---

## 📞 Quick Help

| Issue | Command |
|-------|---------|
| Start everything | `docker-compose up -d` |
| Stop everything | `docker-compose down` |
| View logs | `docker-compose logs -f` |
| Restart service | `docker-compose restart backend` |
| Check status | `docker-compose ps` |
| Open dashboard | `start http://localhost:3000` |
| Test API | `.\test-api.ps1` |
| Clear data | Click "Clear All Data" button |

---

## ✅ Success Checklist

Before presenting or using:

- [ ] Docker Desktop is running
- [ ] All 4 services show "Up" status
- [ ] Dashboard loads at http://localhost:3000
- [ ] WebSocket shows green "Live" indicator
- [ ] Models are trained
- [ ] At least one simulation works
- [ ] Incidents appear in dashboard
- [ ] Can click and view incident details

---

## 🎉 You're Ready!

**The system is now running and ready to use!**

**Next steps:**
1. ✅ Run simulations
2. ✅ View incidents
3. ✅ Read AI explanations
4. ✅ Practice your demo
5. ✅ Show it to others!

**For more help, read:**
- `SIMPLE_GUIDE.md` - Quick start guide
- `DEMO_GUIDE.md` - Presentation guide
- `DIRECTORY_GUIDE.md` - What's in each folder
- `TESTING.md` - How to test everything

---

## 🚀 You're All Set!

The project is running. Open http://localhost:3000 and start detecting threats! 🛡️
