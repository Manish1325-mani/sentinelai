# 🚀 SentinelAI - Simple Setup & Demo Guide

## ⚡ Quick Start (5 Steps)

### Step 1: Open PowerShell in Project Folder
```powershell
cd C:\Users\manis\OneDrive\Desktop\sentinelAI
```

### Step 2: Add Your API Key
```powershell
# Copy the template
Copy-Item backend\.env.example backend\.env

# Open in notepad
notepad backend\.env
```

**Add this line:**
```
ANTHROPIC_API_KEY=your_actual_key_here
```

Get your key from: https://console.anthropic.com/

**Save and close notepad**

### Step 3: Start Everything
```powershell
docker-compose up -d
```

Wait 30 seconds...

### Step 4: Open Dashboard
```powershell
start http://localhost:3000
```

### Step 5: Train Models
Click the **"Train Models"** button in the dashboard.

Wait 15 seconds for success message.

**✅ You're ready!**

---

## 🎬 How to Demo (3 Minutes)

### 1. Show the Dashboard (30 seconds)
**Point out:**
- Stats panel (top) - shows 0 incidents initially
- Timeline chart (middle) - empty graph
- Incident list (bottom left) - no incidents yet
- Simulation panel (right) - attack buttons

**Say:**
> "This is a Security Operations Center dashboard. Right now it's quiet - no threats detected."

---

### 2. Simulate an Attack (30 seconds)
**Click:** "C2 Beacon" button (in simulation panel on right)

**Wait:** 5-10 seconds

**Watch:**
- Numbers in stats panel increase
- Timeline chart fills with colors
- Incidents appear in the list
- Everything updates in real-time!

**Say:**
> "I just simulated a Command & Control attack - malware calling home to the attacker's server. Watch how SentinelAI detects it across multiple systems in real-time."

---

### 3. Show Incident Details (2 minutes)
**Click:** Any "Critical" incident in the list

**Show & Explain:**

**Overview Section:**
> "Here's what was detected:
> - Threat: C2 Beacon (malware communication)
> - Severity: Critical
> - Confidence: 91% (very high)
> - Source: The infected computer's IP"

**Layers Involved:**
> "This is important - it detected the attack in BOTH network and application layers. That's why confidence is so high."

**Narrative (scroll down):**
> "This is the AI explanation. Instead of just saying 'threat detected', it explains WHAT happened and WHY it's suspicious. It says the computer made 15 connections at perfect 30-second intervals - that's automated malware behavior."

**Remediation Steps:**
> "And here's the action plan - step by step instructions:
> 1. Isolate the infected computer
> 2. Block the attacker's server
> 3. Scan for malware
> 4. Investigate how it got infected"

**Say:**
> "This is what makes SentinelAI special - it doesn't just detect threats, it explains them in plain English and tells you exactly what to do."

---

## 🎯 Simple Explanation for Non-Technical People

### The Problem
> "Imagine you're a security guard watching 100 different cameras. One camera shows a suspicious car. Another shows a broken window. A third shows someone running. Separately, these are just random events. Together, they're a burglary in progress. But you can't watch all 100 cameras at once, so you miss it."

### The Solution
> "SentinelAI is like having a super-smart assistant that:
> 1. Watches ALL the cameras at once
> 2. Connects the dots automatically
> 3. Says 'Hey! These three things together mean there's a burglary!'
> 4. Explains exactly what's happening
> 5. Tells you what to do about it
> 
> And it does this in seconds, not hours."

---

## 🎯 Simple Explanation for Technical People

### What It Does
> "SentinelAI is a multi-layer threat correlation engine that:
> 1. Ingests logs from network, endpoint, and application layers
> 2. Uses ML (Isolation Forest + Random Forest) to detect anomalies
> 3. Correlates events across layers using a sliding window algorithm
> 4. Uses Claude LLM to generate plain-English explanations
> 5. Maps to MITRE ATT&CK for compliance
> 6. Delivers real-time updates via WebSocket"

### How It Works
```
Raw Logs → Normalize → ML Detection → Cross-Layer Correlation → LLM Explanation → Dashboard
```

### Tech Stack
- **Backend:** FastAPI, Python, scikit-learn
- **ML:** Isolation Forest (unsupervised), Random Forest (supervised)
- **Queue:** Redis Streams (async processing)
- **Database:** PostgreSQL + TimescaleDB
- **LLM:** Claude Sonnet (Anthropic)
- **Frontend:** React, Recharts, WebSocket
- **Deploy:** Docker Compose

### Performance
- 500+ events/second
- <3.5s end-to-end latency
- Real-time WebSocket updates

---

## 🎨 What Makes It Special

### 1. Cross-Layer Correlation
**Most tools:** Look at one thing (network OR endpoint OR application)
**SentinelAI:** Looks at ALL three and connects them

**Example:**
- Network sees: Failed login attempts
- Application sees: HTTP 401 errors
- Together: Brute force attack (HIGH confidence)

### 2. AI Explanations
**Most tools:** "Threat detected" (not helpful)
**SentinelAI:** "Detected C2 beacon. Source made 15 connections at 30-second intervals, consistent with automated malware behavior. Confidence: 91%." (very helpful)

### 3. Confidence Escalation
- Single layer alert = Medium severity (might be false positive)
- Multi-layer alert = Critical severity (definitely real)

### 4. Live Demo Mode
- Click a button → See a real attack
- Perfect for presentations
- No need for real attack data

---

## 📊 Demo Scenarios

### Scenario 1: Brute Force Attack
**Click:** "Brute Force Attack" button

**What happens:**
- Multiple failed login attempts detected
- Seen in network AND application layers
- Severity: Medium to High
- Narrative explains: "Multiple authentication failures"

**Real-world:** Someone trying to guess passwords

---

### Scenario 2: C2 Beacon (Best for Demo!)
**Click:** "C2 Beacon" button

**What happens:**
- Periodic connections to suspicious server
- Perfect 30-second intervals
- Severity: Critical
- Narrative explains: "Automated beacon behavior"

**Real-world:** Ransomware calling home to attacker

---

### Scenario 3: Lateral Movement
**Click:** "Lateral Movement" button

**What happens:**
- Connections to multiple internal computers
- Using SMB/RDP protocols
- Severity: High
- Narrative explains: "Network traversal"

**Real-world:** Attacker spreading through your network

---

### Scenario 4: Data Exfiltration
**Click:** "Data Exfiltration" button

**What happens:**
- Large data transfer detected
- Sensitive file access
- External destination
- Severity: Critical
- Narrative explains: "Large data transfer to external host"

**Real-world:** Attacker stealing your data

---

## ✅ Pre-Demo Checklist

**5 minutes before presenting:**

1. [ ] Open PowerShell in project folder
2. [ ] Run: `docker-compose up -d`
3. [ ] Wait 30 seconds
4. [ ] Open: http://localhost:3000
5. [ ] Click "Train Models" button
6. [ ] Wait for success message
7. [ ] Test one simulation (then clear data)
8. [ ] Zoom browser to 125% (Ctrl + +)
9. [ ] Close other tabs
10. [ ] Take a deep breath - you got this! 😊

---

## 🆘 If Something Goes Wrong

### Dashboard won't load
```powershell
# Restart everything
docker-compose restart

# Wait 30 seconds, try again
start http://localhost:3000
```

### No incidents appearing
1. Check "Live" indicator is green
2. Click "Train Models" again
3. Wait 15 seconds
4. Try simulation again

### Docker won't start
1. Open Docker Desktop
2. Wait for it to fully start
3. Try `docker-compose up -d` again

### Still not working?
**Backup plan:** Show the code and explain the architecture instead!

---

## 🎤 Simple Demo Script (Read This Out Loud)

> "Hi everyone! I'm going to show you SentinelAI - a system that helps security teams detect sophisticated cyber attacks.
>
> The problem is this: security teams get thousands of alerts every day from different tools. They can't connect the dots fast enough, and real attacks slip through.
>
> SentinelAI solves this by watching everything - network, computers, and applications - and automatically connecting related events.
>
> Let me show you. This is the dashboard. Right now, everything is quiet.
>
> [Click C2 Beacon button]
>
> I just simulated a real attack - malware calling home to the attacker's server. Watch...
>
> [Wait for incidents to appear]
>
> There! In just seconds, SentinelAI detected it, analyzed it, and classified it as Critical.
>
> [Click on incident]
>
> Here's what makes this special. It doesn't just say 'threat detected.' It explains WHAT happened - the computer made 15 connections at perfect 30-second intervals. That's automated malware behavior. It even tells you exactly what to do about it.
>
> This is what modern threat detection should look like - fast, accurate, and actually helpful."

**Practice this 3 times before presenting!**

---

## 📞 Need Help?

**Check these files:**
- `DEMO_GUIDE.md` - Full presentation guide
- `SETUP.md` - Detailed setup instructions
- `TESTING.md` - How to test everything
- `ARCHITECTURE.md` - How it works technically

**Quick commands:**
```powershell
# View logs
docker-compose logs -f

# Restart backend
docker-compose restart backend

# Stop everything
docker-compose down

# Start everything
docker-compose up -d
```

---

## 🎉 You're Ready!

**Remember:**
1. Start Docker
2. Add API key
3. Run `docker-compose up -d`
4. Train models
5. Click simulation button
6. Show incident details
7. Explain the value

**You got this! 🚀**
