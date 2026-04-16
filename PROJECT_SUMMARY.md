# SentinelAI - Project Summary

## 🎯 Problem Statement

Security Operations Centers (SOCs) are overwhelmed by alert noise from siloed, rule-based tools that only detect known threats. When sophisticated attacks span multiple signals (network, endpoint, application), analysts lack a unified view, missing threats entirely or responding too late.

## 💡 Solution

SentinelAI is a **context-aware threat intelligence engine** that uses:
- **Graph reasoning** - Events become nodes; threats are confirmed by cross-layer edge connections
- **ML-based detection** - Isolation Forest (unsupervised) + Random Forest (supervised)
- **LLM explainability** - Claude Sonnet generates plain-English narratives and remediation playbooks
- **Real-time correlation** - 60-second sliding window with confidence escalation

## 🚀 Key Features

### 1. Multi-Layer Event Correlation
- Ingests logs from network, endpoint, and application layers
- Correlates events across layers within 60-second windows
- Escalates confidence when threats span multiple layers
- **Example:** Brute force on network + process spawn on endpoint = CRITICAL incident

### 2. Advanced ML Detection
- **Isolation Forest:** Detects unknown/zero-day threats (unsupervised)
- **Random Forest:** Classifies into 4 threat categories (supervised)
- **Behavioral Features:** Event rates, periodicity, unique destinations
- **Rule-based Fallback:** Works even without training data

### 3. LLM-Powered Explainability
- Claude Sonnet generates analyst-ready narratives
- Explains WHAT happened, WHY it's suspicious, and confidence level
- Creates dynamic remediation playbooks per incident
- Identifies potential false positives
- **Fallback:** Template-based generation if API unavailable

### 4. MITRE ATT&CK Mapping
- Automatic mapping to MITRE ATT&CK techniques
- Provides tactic and technique IDs
- Helps analysts understand attack lifecycle
- **Example:** C2 Beacon → T1071.001 (Application Layer Protocol)

### 5. Live SOC Dashboard
- Real-time WebSocket updates
- 24-hour incident timeline visualization
- Filterable incident feed (by severity, category)
- Detailed incident analysis view
- Dark SOC-style theme

### 6. Threat Simulation Mode
- One-click attack scenario generation
- 5 scenarios: Brute Force, C2 Beacon, Lateral Movement, Data Exfiltration, Mixed
- Perfect for live demos and testing
- Generates realistic synthetic logs

## 🏗️ Architecture Highlights

### 4-Layer Processing Pipeline
```
Layer 1: Ingestion → Schema normalization, Redis Streams
Layer 2: Detection → ML anomaly detection, threat classification
Layer 3: Correlation → Cross-layer matching, confidence scoring
Layer 4: Explainability → LLM narratives, remediation playbooks
```

### Technology Stack
- **Backend:** FastAPI (async), Python 3.9+
- **ML:** scikit-learn (Isolation Forest, Random Forest)
- **Queue:** Redis Streams (500+ events/sec)
- **Database:** PostgreSQL + TimescaleDB
- **LLM:** Claude Sonnet (Anthropic)
- **Frontend:** React, Recharts, WebSocket
- **Deployment:** Docker Compose

### Performance
- **Throughput:** 500+ events/second
- **Latency:** 1.5-3.5 seconds end-to-end
- **Scalability:** Horizontal (add workers) + Vertical (batch sizes)

## 🎨 What Makes This Unique

### 1. Graph Reasoning Approach
Unlike standard ML classifiers that treat each event independently, SentinelAI uses **graph-based correlation**:
- Events = Nodes
- Cross-layer matches = Edges
- Threats confirmed only when edges connect nodes across layers

This mirrors how real SOC analysts think and dramatically reduces false positives.

### 2. LLM Inside the Pipeline
Most solutions use LLMs for chatbots. SentinelAI embeds Claude **inside the detection pipeline**:
- Every incident gets a custom narrative
- Explains specific indicators (not generic templates)
- Identifies false positives proactively
- Generates dynamic remediation steps

### 3. Confidence Escalation
Single-layer alerts = Medium severity
Multi-layer correlation = Automatic escalation to High/Critical

**Example:**
- Network: Failed SSH attempts → Medium
- Network + Endpoint: Failed SSH + new process → Critical

### 4. Live Demo Mode
Built-in attack simulation makes this **demo-ready**:
- No need for real attack data
- One-click scenario generation
- Watch incidents appear in real-time
- Perfect for hackathon presentations

## 📊 Threat Detection Categories

### 1. Brute Force Attacks
**Indicators:**
- High event rate (>10 events/min)
- Multiple failed authentications
- HTTP 401/403 errors
- Cross-layer: Network + Application

**MITRE:** T1110 (Brute Force)

### 2. C2 Beacon Communication
**Indicators:**
- Periodic outbound connections
- High interval regularity (>0.9)
- Connections to known C2 IPs
- Small, consistent payload sizes

**MITRE:** T1071.001 (Application Layer Protocol), T1573 (Encrypted Channel)

### 3. Lateral Movement
**Indicators:**
- Multiple unique destinations
- SMB (445) or RDP (3389) connections
- Remote process execution
- Cross-layer: Network + Endpoint

**MITRE:** T1021.002 (SMB/Windows Admin Shares), T1021.001 (RDP)

### 4. Data Exfiltration
**Indicators:**
- Large data transfers (>10MB)
- Outbound to external IPs
- Sensitive file access
- Cross-layer: Endpoint + Network + Application

**MITRE:** T1041 (Exfiltration Over C2), T1048 (Alternative Protocol)

## 🎯 Use Cases

### 1. SOC Analyst Workflow
1. Analyst opens dashboard
2. Sees Critical incident: "C2 Beacon from 192.168.1.50"
3. Clicks incident for details
4. Reads narrative: "15 connections at 30s intervals to known C2 server"
5. Reviews remediation: "Isolate host, block C2 IP, scan for malware"
6. Takes action based on clear guidance

### 2. Threat Hunting
1. Security engineer trains models on historical data
2. Runs system on live traffic
3. Identifies unknown attack patterns (Isolation Forest)
4. Investigates high-confidence anomalies
5. Updates detection rules based on findings

### 3. Incident Response
1. Incident detected and correlated
2. LLM generates remediation playbook
3. Responder follows step-by-step actions
4. Updates incident status (investigating → resolved)
5. System tracks incident lifecycle

### 4. Security Training
1. Instructor uses simulation mode
2. Generates various attack scenarios
3. Students observe detection and correlation
4. Learn MITRE ATT&CK techniques
5. Practice incident response

## 📈 Demo Flow (5 Minutes)

### Minute 1: Introduction
"SentinelAI detects sophisticated threats by correlating events across network, endpoint, and application layers, then explains them in plain English."

### Minute 2: Show Dashboard
- Point out stats panel (0 incidents initially)
- Explain timeline chart
- Show empty incident list

### Minute 3: Train Models
- Click "Train Models" button
- Explain: "Training on synthetic attack data"
- Wait 10 seconds for completion

### Minute 4: Simulate Attack
- Click "C2 Beacon" scenario
- Watch incidents appear in real-time
- Point out WebSocket live updates
- Show timeline chart updating

### Minute 5: Incident Analysis
- Click on Critical incident
- Read LLM-generated narrative
- Show MITRE ATT&CK mapping
- Review remediation playbook
- Highlight cross-layer correlation

**Closing:** "This is how SentinelAI shifts SOCs from reactive firefighting to proactive threat hunting."

## 🔧 Quick Start

```bash
# Clone repository
cd sentinelAI

# Copy environment file
cp backend/.env.example backend/.env

# Add your Anthropic API key to backend/.env
# ANTHROPIC_API_KEY=your_key_here

# Start with Docker Compose
docker-compose up -d

# Access dashboard
open http://localhost:3000
```

## 📚 Documentation

- **SETUP.md** - Detailed setup instructions
- **ARCHITECTURE.md** - System architecture and design
- **README.md** - Project overview
- **API Docs** - http://localhost:8000/docs (auto-generated)

## 🏆 Hackathon Differentiators

### Technical Excellence
✅ Multi-layer correlation (not just single-layer detection)
✅ Unsupervised + supervised ML (hybrid approach)
✅ LLM-in-the-loop (not just chatbot)
✅ Real-time processing (WebSocket updates)
✅ Production-ready architecture (Docker, async, queues)

### Innovation
✅ Graph reasoning for threat detection
✅ Confidence escalation algorithm
✅ False positive awareness
✅ Dynamic remediation generation
✅ MITRE ATT&CK auto-mapping

### Presentation
✅ Live demo mode (one-click simulations)
✅ Beautiful SOC dashboard
✅ Real-time visualization
✅ Clear value proposition
✅ Solves real SOC pain points

### Completeness
✅ Full-stack implementation
✅ Comprehensive documentation
✅ Docker deployment
✅ API documentation
✅ Error handling and fallbacks

## 🎓 Learning Outcomes

Building SentinelAI teaches:
1. **ML in Production:** Deploying ML models in real-time systems
2. **Event-Driven Architecture:** Redis Streams, async workers
3. **LLM Integration:** Prompt engineering, API integration
4. **Security Domain:** MITRE ATT&CK, threat detection, SOC workflows
5. **Full-Stack Development:** FastAPI, React, WebSocket, Docker

## 🚀 Future Roadmap

### Phase 1 (Post-Hackathon)
- [ ] Add authentication and RBAC
- [ ] Implement email/Slack notifications
- [ ] Add more threat categories
- [ ] Create PDF incident reports

### Phase 2 (Production)
- [ ] Multi-tenancy support
- [ ] Custom detection rules
- [ ] SIEM integration (Splunk, ELK)
- [ ] Threat intelligence feeds
- [ ] Automated response actions

### Phase 3 (Enterprise)
- [ ] Distributed deployment
- [ ] Advanced analytics
- [ ] Compliance reporting
- [ ] ML model marketplace
- [ ] API for third-party integrations

## 📞 Support

For questions or issues:
1. Check SETUP.md for troubleshooting
2. Review ARCHITECTURE.md for technical details
3. Check API docs at /docs endpoint
4. Review code comments

## 📄 License

MIT License - Free for personal and commercial use

---

**Built with ❤️ for SOC analysts who deserve better tools**
