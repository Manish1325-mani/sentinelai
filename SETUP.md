# SentinelAI Setup Guide

## Quick Start (Recommended)

### Using Docker Compose

1. **Clone and navigate to project**
```bash
cd sentinelAI
```

2. **Create environment file**
```bash
cp backend/.env.example backend/.env
```

3. **Edit `.env` and add your Anthropic API key**
```
ANTHROPIC_API_KEY=your_actual_api_key_here
```

4. **Start all services**
```bash
docker-compose up -d
```

5. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Manual Setup

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 14+
- Redis 7+

### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
python -m venv venv
source venv/bin/activate 
```

4. **Create `.env` file**
```bash
cp .env.example .env
```

5. **Configure environment variables**
Edit `.env` and set:
- `ANTHROPIC_API_KEY` - Your Claude API key
- `REDIS_URL` - Redis connection URL
- `DATABASE_URL` - PostgreSQL connection URL

6. **Start PostgreSQL and Redis**
```bash
# PostgreSQL
docker run -d --name sentinelai-postgres \
  -e POSTGRES_USER=sentinelai \
  -e POSTGRES_PASSWORD=sentinelai \
  -e POSTGRES_DB=sentinelai \
  -p 5432:5432 \
  timescale/timescaledb:latest-pg14

# Redis
docker run -d --name sentinelai-redis \
  -p 6379:6379 \
  redis:7-alpine
```

7. **Run the backend**
```bash
python -m uvicorn main:app --reload
```

### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start development server**
```bash
npm start
```

4. **Access application**
Open http://localhost:3000

## First Steps

### 1. Train ML Models
Click "Train Models" button in the simulation panel to train the detection models on synthetic data.

### 2. Run Attack Simulation
Choose an attack scenario from the simulation panel:
- **Brute Force Attack** - Multiple failed authentication attempts
- **C2 Beacon** - Periodic command & control communication
- **Lateral Movement** - Network traversal via SMB/RDP
- **Data Exfiltration** - Large data transfer to external host
- **Mixed Traffic** - Normal traffic with random attacks

### 3. Monitor Incidents
Watch as incidents appear in real-time on the dashboard. Click on any incident to view:
- Detailed narrative explanation
- MITRE ATT&CK mapping
- Remediation playbook
- Cross-layer correlation details

## API Endpoints

### Core Endpoints
- `GET /` - Health check
- `GET /api/stats` - System statistics
- `GET /api/incidents` - List incidents
- `GET /api/incidents/{id}` - Get incident details
- `GET /api/events` - List events
- `GET /api/timeline` - Incident timeline
- `POST /api/ingest` - Ingest single event
- `POST /api/ingest/batch` - Ingest batch of events
- `POST /api/simulate/{scenario}` - Simulate attack
- `POST /api/train` - Train ML models
- `POST /api/clear` - Clear all data
- `WS /ws` - WebSocket for live updates

### Example API Usage

**Simulate Brute Force Attack:**
```bash
curl -X POST http://localhost:8000/api/simulate/brute_force
```

**Get Statistics:**
```bash
curl http://localhost:8000/api/stats
```

**List Incidents:**
```bash
curl http://localhost:8000/api/incidents?limit=10
```

## Architecture Overview

### Layer 1: Ingestion
- Multi-source log ingestion (Network, Endpoint, Application)
- Schema normalization using Pydantic
- Redis Streams for async processing

### Layer 2: Detection
- Isolation Forest for unsupervised anomaly detection
- Random Forest for supervised threat classification
- Feature extraction with behavioral analysis

### Layer 3: Correlation
- 60-second sliding window correlation
- Cross-layer confidence escalation
- MITRE ATT&CK mapping

### Layer 4: Explainability
- Claude Sonnet for narrative generation
- Dynamic remediation playbooks
- Plain-English threat explanations

## Troubleshooting

### Backend won't start
- Check PostgreSQL is running: `docker ps | grep postgres`
- Check Redis is running: `docker ps | grep redis`
- Verify environment variables in `.env`

### No incidents appearing
- Train models first using "Train Models" button
- Run a simulation using simulation panel
- Check backend logs for errors

### WebSocket not connecting
- Ensure backend is running on port 8000
- Check browser console for connection errors
- Verify CORS settings in backend

### LLM narratives not generating
- Verify `ANTHROPIC_API_KEY` is set correctly
- Check API key has sufficient credits
- System will use fallback narratives if API fails

## Performance Tuning

### High Event Volume
Adjust in `backend/config.py`:
```python
MAX_EVENTS_PER_SECOND = 1000  # Increase from 500
BATCH_SIZE = 200  # Increase from 100
```

### Correlation Window
Adjust time window for correlation:
```python
TIME_WINDOW_SECONDS = 120  # Increase from 60
```

### ML Model Sensitivity
Adjust anomaly detection threshold:
```python
ANOMALY_THRESHOLD = 0.10  # Decrease for more sensitive (more false positives)
```

## Production Deployment

### Security Considerations
1. Change default database credentials
2. Use environment-specific `.env` files
3. Enable HTTPS/TLS for all connections
4. Implement authentication/authorization
5. Rate limit API endpoints
6. Secure Redis with password
7. Use secrets management (AWS Secrets Manager, HashiCorp Vault)

### Scaling
1. Deploy multiple backend workers
2. Use Redis Cluster for high availability
3. Implement PostgreSQL replication
4. Use load balancer for API
5. Deploy frontend to CDN

### Monitoring
1. Enable application logging
2. Set up metrics collection (Prometheus)
3. Configure alerting (PagerDuty, Slack)
4. Monitor queue depths
5. Track ML model performance

## License
MIT License - See LICENSE file for details
