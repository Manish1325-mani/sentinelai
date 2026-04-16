# SentinelAI - Context-Aware Threat Intelligence Engine

## Overview
SentinelAI is a multi-layer event correlation engine that uses graph reasoning and LLM-powered explainability to detect sophisticated threats across network, endpoint, and application layers.

## Architecture
- **Layer 1**: Multi-source log ingestion (Network, Endpoint, HTTP)
- **Layer 2**: ML-based anomaly detection (Isolation Forest + Random Forest)
- **Layer 3**: Cross-layer correlation engine with confidence scoring
- **Layer 4**: LLM-powered explainability (Claude Sonnet)

## Features
- Real-time threat detection (500+ events/sec)
- Cross-layer correlation with confidence escalation
- MITRE ATT&CK mapping
- Plain-English threat narratives
- Live SOC dashboard with WebSocket updates
- Threat simulation mode

## Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- Docker & Docker Compose
- Redis
- PostgreSQL

### Setup

1. **Backend Setup**
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

2. **Frontend Setup**
```bash
cd frontend
npm install
npm start
```

3. **Docker Compose (Recommended)**
```bash
docker-compose up -d
```

### Environment Variables
Create `.env` file in backend directory:
```
ANTHROPIC_API_KEY=your_api_key_here
REDIS_URL=redis://localhost:6379
DATABASE_URL=postgresql://user:pass@localhost:5432/sentinelai
```

## Tech Stack
- **Backend**: FastAPI, Python 3.9+
- **ML**: scikit-learn, pandas, numpy
- **Queue**: Redis Streams
- **Database**: PostgreSQL + TimescaleDB
- **LLM**: Claude Sonnet (Anthropic)
- **Frontend**: React, Recharts, shadcn/ui
- **Deployment**: Docker Compose

## Threat Categories
1. Brute Force Attacks
2. Lateral Movement
3. Data Exfiltration
4. C2 Beacon Communication

## License
MIT
