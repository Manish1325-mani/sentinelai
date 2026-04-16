# LinkedIn Post - SentinelAI Project

---

## 🛡️ Engineering SentinelAI: Solving Alert Fatigue with Cross-Layer Correlation & LLMs

Modern SOCs are drowning in noise. Siloed security tools detect anomalies in isolation, leading to high false-positive rates and missed multi-vector attacks that span network, endpoint, and application layers.

I engineered **SentinelAI** to address this by shifting from simple detection to **context-aware correlation**. Instead of treating every alert as a verdict, SentinelAI treats them as hypotheses—confirming threats only when evidence spans multiple layers.

## ⚙️ Technical Architecture

**Event-Driven Ingestion:** Built an async pipeline using **Redis Streams** to handle high-throughput log ingestion (500+ events/sec) from heterogeneous sources across network, endpoint, and application layers.

**Hybrid Detection Engine:** Combined **Isolation Forest** (for unsupervised anomaly detection) with **Random Forest** (for signature-based classification) to balance novel threat discovery with low-latency pattern matching. Extracted 20+ behavioral features including event rates, periodicity, and protocol anomalies.

**Sliding-Window Correlation:** Implemented a custom **60-second sliding window algorithm** that groups events by Source IP. If an IP triggers alerts across ≥2 layers, severity escalates from Medium to Critical, mimicking senior analyst logic. This graph-based approach treats events as nodes and cross-layer matches as edges—threats are confirmed only when edges connect nodes across layers.

**LLM-Driven Explainability:** Integrated **Claude Sonnet (Anthropic)** to transform raw JSON alerts into plain-English narratives and dynamic **MITRE ATT&CK-aligned remediation playbooks**. This reduces analyst cognitive load by answering "Why is this malicious?" instantly. Each incident gets a custom narrative explaining specific indicators, not generic templates.

**Resilient Design:** Implemented fallback templates to ensure system continuity if the LLM API encounters latency or errors. The system remains operational even without LLM access.

## 🎯 Key Innovations

**Graph Reasoning Approach:** Unlike standard ML classifiers that treat each event independently, SentinelAI uses graph-based correlation where threats are confirmed only through cross-layer evidence. This dramatically reduces false positives.

**Confidence Escalation:** Single-layer alerts remain Medium severity. Multi-layer correlation triggers automatic escalation to High/Critical based on threat category weight, confidence level, and number of layers involved.

**Real-Time SOC Dashboard:** Built with **React + WebSocket** for live incident updates. Analysts see threats appear in real-time with 24-hour timeline visualization, filterable feeds, and detailed incident analysis.

**Threat Simulation Mode:** One-click attack scenario generation (Brute Force, C2 Beacon, Lateral Movement, Data Exfiltration) makes the system demo-ready and perfect for security training.

## 🔍 Threat Detection Categories

✅ **Brute Force Attacks** - High event rates + failed auth + HTTP 401/403 errors  
✅ **C2 Beacon Communication** - Periodic outbound connections with high regularity  
✅ **Lateral Movement** - SMB/RDP connections + remote process execution  
✅ **Data Exfiltration** - Large transfers to external IPs + sensitive file access  

All mapped to **MITRE ATT&CK** techniques for standardized threat intelligence.

## 💡 Key Takeaways

This project reinforced the importance of **correlation over collection**. By connecting dots across silos, we can drastically reduce false positives and enable faster, more confident incident response.

**Technical Stack:**  
Backend: FastAPI (async), Python 3.9+  
ML: scikit-learn (Isolation Forest, Random Forest)  
Queue: Redis Streams  
Database: PostgreSQL + TimescaleDB  
LLM: Claude Sonnet (Anthropic)  
Frontend: React, Recharts, WebSocket  
Deployment: Docker Compose  

**Performance:**  
- 500+ events/second throughput  
- 1.5-3.5 seconds end-to-end latency  
- Horizontal scalability via worker processes  

🔗 **Explore the codebase:** [GitHub Repository Link]

#Cybersecurity #SystemDesign #MachineLearning #FastAPI #React #ClaudeSonnet #SOC #ThreatIntelligence #Engineering #Python #Docker #Redis #PostgreSQL #MITREATTACK #SecurityAutomation #LLM #AI

---

## Alternative Shorter Version (For Character Limits)

---

## 🛡️ Built SentinelAI: Context-Aware Threat Intelligence Engine

SOCs are drowning in alert noise. I engineered **SentinelAI** to solve this through **cross-layer correlation** and **LLM explainability**.

**Key Features:**
✅ Hybrid ML detection (Isolation Forest + Random Forest)  
✅ 60-second sliding window correlation across network/endpoint/application layers  
✅ Claude Sonnet integration for plain-English narratives  
✅ MITRE ATT&CK auto-mapping  
✅ Real-time WebSocket dashboard  
✅ 500+ events/sec throughput  

**The Innovation:** Treats events as graph nodes—threats confirmed only when edges connect across layers. Single-layer alerts stay Medium; multi-layer correlation escalates to Critical.

**Tech Stack:** FastAPI, Redis Streams, PostgreSQL, scikit-learn, React, Docker

This shifts SOCs from reactive firefighting to proactive threat hunting.

🔗 **GitHub:** [Link]

#Cybersecurity #MachineLearning #FastAPI #SOC #ThreatIntelligence #Python #LLM

---

## Tips for Your LinkedIn Post

1. **Add a compelling image:** Screenshot of your dashboard showing a Critical incident with the narrative visible

2. **Tag relevant people/companies:**
   - Tag Anthropic if you want to highlight Claude integration
   - Tag any mentors or collaborators
   - Tag your university/bootcamp if applicable

3. **Timing:** Post during business hours (Tuesday-Thursday, 9 AM - 11 AM works best)

4. **Engagement hooks:**
   - Start with a question: "What if your SOC could explain threats in plain English?"
   - Use a stat: "SOC analysts spend 25% of their time on false positives..."
   - Tell a story: "During a recent security incident simulation..."

5. **Call to action:**
   - "Check out the code and let me know your thoughts!"
   - "Would love feedback from security professionals"
   - "Open to collaboration on future enhancements"

6. **Follow-up comments:**
   - Post a comment with technical deep-dive details
   - Share a demo video link
   - Add architecture diagram

7. **Hashtag strategy:**
   - Use 5-10 relevant hashtags
   - Mix popular (#Cybersecurity) with niche (#MITREATTACK)
   - Don't overdo it (looks spammy)

8. **Document format:**
   - Use emojis sparingly for visual breaks
   - Keep paragraphs short (2-3 lines max)
   - Use bullet points for readability
   - Bold key terms

Good luck with your post! 🚀
