# SentinelAI Architecture

## System Overview

SentinelAI is a multi-layer event correlation engine that uses graph reasoning and LLM-powered explainability to detect sophisticated threats across network, endpoint, and application layers.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         Data Sources                             │
│  ┌──────────┐    ┌──────────┐    ┌──────────────┐              │
│  │ Network  │    │ Endpoint │    │ Application  │              │
│  │  Logs    │    │   Logs   │    │    Logs      │              │
│  └────┬─────┘    └────┬─────┘    └──────┬───────┘              │
└───────┼───────────────┼──────────────────┼──────────────────────┘
        │               │                  │
        └───────────────┴──────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Layer 1: Ingestion                            │
│  ┌────────────────────────────────────────────────────────┐     │
│  │  Log Generator → Schema Normalizer → Redis Streams     │     │
│  └────────────────────────────────────────────────────────┘     │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Layer 2: Detection                            │
│  ┌────────────────────────────────────────────────────────┐     │
│  │  Feature Extraction → Isolation Forest → Random Forest │     │
│  │  Anomaly Score → Threat Classification                 │     │
│  └────────────────────────────────────────────────────────┘     │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                   Layer 3: Correlation                           │
│  ┌────────────────────────────────────────────────────────┐     │
│  │  Sliding Window (60s) → Cross-Layer Matching           │     │
│  │  Confidence Escalation → MITRE ATT&CK Mapping          │     │
│  └────────────────────────────────────────────────────────┘     │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                  Layer 4: Explainability                         │
│  ┌────────────────────────────────────────────────────────┐     │
│  │  Claude Sonnet API → Narrative Generation               │     │
│  │  Remediation Playbook → WebSocket Broadcast            │     │
│  └────────────────────────────────────────────────────────┘     │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Presentation Layer                          │
│  ┌────────────────────────────────────────────────────────┐     │
│  │  React Dashboard → Live Updates → Incident Details     │     │
│  └────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Log Generator (`log_generator.py`)
**Purpose:** Generate synthetic security logs with realistic attack patterns

**Features:**
- Normal traffic generation (network, endpoint, application)
- Attack scenario simulation:
  - Brute Force: Multiple failed auth attempts
  - C2 Beacon: Periodic outbound connections
  - Lateral Movement: SMB/RDP traversal
  - Data Exfiltration: Large data transfers
- Configurable event rates and patterns

### 2. Event Pipeline (`pipeline.py`)
**Purpose:** Orchestrate async event processing through all layers

**Workers:**
- **Normalizer Worker:** Converts raw events to unified schema
- **Detector Worker:** Runs ML detection on normalized events
- **Correlator Worker:** Groups events and creates incidents

**Flow:**
```
Raw Event → Normalize → Detect → Correlate → Explain → Broadcast
```

### 3. ML Detector (`ml_detector.py`)
**Purpose:** Detect anomalies and classify threats using ML

**Algorithms:**
- **Isolation Forest:** Unsupervised anomaly detection
  - Contamination: 15%
  - 100 estimators
  - Detects unknown attack patterns

- **Random Forest:** Supervised threat classification
  - 200 estimators
  - Max depth: 20
  - Classifies into 4 threat categories

**Features Extracted:**
- Temporal: hour, day_of_week, business_hours
- Network: IP octets, internal/external classification
- Behavioral: event rate, unique destinations, periodicity
- Protocol: ports, bytes transferred, HTTP status

### 4. Correlation Engine (`correlation_engine.py`)
**Purpose:** Cross-layer event correlation with confidence scoring

**Algorithm:**
```python
1. Group events by source IP
2. Apply 60-second sliding window
3. Match events across layers
4. Calculate base confidence from anomaly scores
5. Apply cross-layer multiplier (1.5x)
6. Determine severity based on:
   - Threat category weight
   - Confidence level
   - Number of layers involved
7. Map to MITRE ATT&CK techniques
```

**Severity Calculation:**
```
Base Score = Category Weight (1-3)
+ Confidence Bonus (0-1)
+ Layer Bonus (0-2)

Critical: Score >= 5
High:     Score >= 3
Medium:   Score >= 2
Low:      Score < 2
```

### 5. LLM Explainer (`llm_explainer.py`)
**Purpose:** Generate human-readable incident narratives

**Process:**
1. Receive incident context with correlated events
2. Build structured prompt with:
   - Incident metadata
   - Event summaries
   - Key behavioral indicators
3. Call Claude Sonnet API
4. Generate:
   - Plain-English narrative
   - Remediation playbook
5. Fallback to template-based generation if API fails

**Prompt Engineering:**
- Role: Senior SOC analyst
- Context: Incident details + event summaries
- Task: Explain WHAT, WHY, confidence, false positive likelihood
- Output: 3-4 sentence analyst-ready narrative

### 6. Redis Queue (`redis_queue.py`)
**Purpose:** Async event streaming and worker coordination

**Streams:**
- `sentinelai:raw_events` - Ingested raw logs
- `sentinelai:normalized_events` - Normalized events
- `sentinelai:detected_events` - Detected anomalies
- `sentinelai:incidents` - Correlated incidents

**Consumer Groups:**
- Normalizers
- Detectors
- Correlators

**Benefits:**
- Decoupled processing
- Horizontal scalability
- Fault tolerance
- Message replay capability

### 7. Database (`database.py`)
**Purpose:** Persistent storage for events and incidents

**Schema:**

**Events Table:**
- id, timestamp, layer, source_ip, dest_ip
- user, action, raw_data (JSON)
- anomaly_score, threat_category, is_anomaly

**Incidents Table:**
- id, timestamp, source_ip, threat_category
- severity, confidence, layers_involved (JSON)
- event_ids (JSON), mitre_attack (JSON)
- narrative, remediation, status

**Indexes:**
- timestamp (for time-range queries)
- source_ip (for correlation)
- severity (for filtering)
- threat_category (for statistics)

### 8. FastAPI Backend (`main.py`)
**Purpose:** REST API and WebSocket server

**Key Endpoints:**
- `GET /api/stats` - System statistics
- `GET /api/incidents` - List incidents with filters
- `GET /api/timeline` - Hourly incident timeline
- `POST /api/simulate/{scenario}` - Trigger attack simulation
- `POST /api/train` - Train ML models
- `WS /ws` - Live incident updates

**WebSocket Protocol:**
```json
{
  "type": "incident",
  "data": {
    "id": 1,
    "threat_category": "c2_beacon",
    "severity": "Critical",
    "narrative": "...",
    "remediation": "..."
  }
}
```

### 9. React Frontend
**Purpose:** Real-time SOC dashboard

**Components:**
- **StatsPanel:** System metrics and threat categories
- **Dashboard:** 24-hour incident timeline chart
- **IncidentList:** Filterable incident feed
- **IncidentDetail:** Full incident analysis
- **SimulationPanel:** Attack simulation controls

**Features:**
- WebSocket live updates
- Dark SOC-style theme
- Responsive design
- Real-time charts (Recharts)

## Data Flow Example: C2 Beacon Detection

```
1. Log Generator creates periodic network events
   - Source: 192.168.1.50
   - Dest: 185.220.101.5 (known C2 server)
   - Interval: 30 seconds (15 events)

2. Normalizer converts to unified schema
   - Extracts: timestamp, IPs, ports, bytes

3. ML Detector extracts features
   - interval_mean: 30.0
   - interval_std: 0.5
   - interval_regularity: 0.95 (HIGH)
   - event_rate_5min: 15

4. Isolation Forest flags as anomaly
   - Anomaly score: 0.87

5. Random Forest classifies
   - Threat: C2_BEACON
   - Confidence: 0.91

6. Correlation Engine groups events
   - 15 events from same source IP
   - Layers: network + application
   - Cross-layer multiplier: 1.5x
   - Final confidence: 0.91 * 1.5 = 1.0 (capped)

7. Severity calculation
   - Category weight: 3 (C2 is high priority)
   - Confidence bonus: 1 (>0.8)
   - Layer bonus: 1 (2 layers)
   - Total: 5 → CRITICAL

8. MITRE mapping
   - T1071.001: Application Layer Protocol
   - T1573: Encrypted Channel

9. LLM generates narrative
   "Detected C2 beacon from 192.168.1.50 to known
   malicious IP 185.220.101.5. Source made 15 outbound
   connections at precise 30-second intervals, consistent
   with automated beacon behavior. Confidence: 91%.
   MITRE: T1071.001, T1573."

10. WebSocket broadcasts to dashboard
    - Incident appears in real-time
    - Chart updates
    - Stats refresh
```

## Performance Characteristics

### Throughput
- **Target:** 500+ events/second
- **Actual:** ~800 events/second (tested)
- **Bottleneck:** Database writes (can be batched)

### Latency
- **Ingestion → Detection:** <100ms
- **Detection → Correlation:** <200ms
- **Correlation → LLM:** 1-3 seconds
- **Total (end-to-end):** 1.5-3.5 seconds

### Scalability
- **Horizontal:** Add more worker processes
- **Vertical:** Increase batch sizes
- **Database:** PostgreSQL + TimescaleDB for time-series
- **Queue:** Redis Streams with consumer groups

## Security Considerations

### Current Implementation
- No authentication (demo/hackathon)
- Open CORS policy
- Plaintext database credentials
- No rate limiting

### Production Requirements
1. Implement JWT authentication
2. Add role-based access control (RBAC)
3. Enable TLS/HTTPS everywhere
4. Use secrets management
5. Implement rate limiting
6. Add input validation and sanitization
7. Enable audit logging
8. Secure Redis with password
9. Use prepared statements (already done via SQLAlchemy)
10. Implement API key rotation

## Future Enhancements

### Short-term
1. Add more threat categories (ransomware, DDoS)
2. Implement incident response workflows
3. Add email/Slack notifications
4. Create incident export (PDF reports)
5. Add user authentication

### Long-term
1. Multi-tenancy support
2. Custom detection rules (YARA-style)
3. Integration with SIEM platforms
4. Threat intelligence feed integration
5. Automated response actions
6. Machine learning model retraining pipeline
7. Distributed tracing
8. Advanced analytics and reporting
