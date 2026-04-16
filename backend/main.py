from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
import asyncio
import json
from datetime import datetime, timedelta

from config import settings
from database import init_db, get_db, Event, Incident
from schemas import RawEvent, IncidentSchema, ThreatCategory, Severity
from log_generator import LogGenerator
from pipeline import EventPipeline
from redis_queue import RedisQueue
from ml_detector import ThreatDetector

app = FastAPI(title="SentinelAI API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global instances
pipeline = EventPipeline()
log_generator = LogGenerator()
redis_queue = RedisQueue()
websocket_connections = []

@app.on_event("startup")
async def startup_event():
    """Initialize database and start pipeline"""
    init_db()
    print("Database initialized")
    
    # Start pipeline in background
    asyncio.create_task(pipeline.start())
    print("Pipeline started")
    
    # Start incident broadcaster
    asyncio.create_task(broadcast_incidents())
    print("Incident broadcaster started")

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    await pipeline.stop()
    print("Pipeline stopped")

# WebSocket endpoint for live updates
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    websocket_connections.append(websocket)
    print(f"WebSocket connected. Total connections: {len(websocket_connections)}")
    
    try:
        while True:
            # Keep connection alive
            await websocket.receive_text()
    except WebSocketDisconnect:
        websocket_connections.remove(websocket)
        print(f"WebSocket disconnected. Total connections: {len(websocket_connections)}")

async def broadcast_incidents():
    """Background task to broadcast incidents to all WebSocket clients"""
    last_id = "0-0"
    
    while True:
        try:
            # Read new incidents from Redis stream
            messages = redis_queue.redis_client.xread(
                {redis_queue.incident_stream: last_id},
                count=10,
                block=1000
            )
            
            for stream, message_list in messages:
                for message_id, data in message_list:
                    incident_data = json.loads(data['data'])
                    
                    # Broadcast to all connected clients
                    disconnected = []
                    for ws in websocket_connections:
                        try:
                            await ws.send_json({
                                "type": "incident",
                                "data": incident_data
                            })
                        except Exception as e:
                            print(f"Error sending to WebSocket: {e}")
                            disconnected.append(ws)
                    
                    # Remove disconnected clients
                    for ws in disconnected:
                        if ws in websocket_connections:
                            websocket_connections.remove(ws)
                    
                    last_id = message_id
            
            await asyncio.sleep(0.1)
        except Exception as e:
            print(f"Broadcast error: {e}")
            await asyncio.sleep(1)

# API Endpoints

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "SentinelAI",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/api/stats")
async def get_stats(db: Session = Depends(get_db)):
    """Get system statistics"""
    try:
        # Count incidents by severity
        total_incidents = db.query(Incident).count()
        critical_incidents = db.query(Incident).filter(Incident.severity == "Critical").count()
        high_incidents = db.query(Incident).filter(Incident.severity == "High").count()
        medium_incidents = db.query(Incident).filter(Incident.severity == "Medium").count()
        low_incidents = db.query(Incident).filter(Incident.severity == "Low").count()
        
        # Count by threat category
        brute_force = db.query(Incident).filter(Incident.threat_category == "brute_force").count()
        c2_beacon = db.query(Incident).filter(Incident.threat_category == "c2_beacon").count()
        lateral_movement = db.query(Incident).filter(Incident.threat_category == "lateral_movement").count()
        data_exfiltration = db.query(Incident).filter(Incident.threat_category == "data_exfiltration").count()
        
        # Count events
        total_events = db.query(Event).count()
        anomalous_events = db.query(Event).filter(Event.is_anomaly == True).count()
        
        # Queue stats
        raw_queue_length = redis_queue.get_stream_length(redis_queue.raw_stream)
        normalized_queue_length = redis_queue.get_stream_length(redis_queue.normalized_stream)
        detected_queue_length = redis_queue.get_stream_length(redis_queue.detected_stream)
        
        return {
            "incidents": {
                "total": total_incidents,
                "by_severity": {
                    "critical": critical_incidents,
                    "high": high_incidents,
                    "medium": medium_incidents,
                    "low": low_incidents
                },
                "by_category": {
                    "brute_force": brute_force,
                    "c2_beacon": c2_beacon,
                    "lateral_movement": lateral_movement,
                    "data_exfiltration": data_exfiltration
                }
            },
            "events": {
                "total": total_events,
                "anomalous": anomalous_events,
                "normal": total_events - anomalous_events
            },
            "queue": {
                "raw": raw_queue_length,
                "normalized": normalized_queue_length,
                "detected": detected_queue_length
            },
            "websocket_connections": len(websocket_connections)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/incidents", response_model=List[IncidentSchema])
async def get_incidents(
    limit: int = 50,
    severity: Optional[str] = None,
    threat_category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get list of incidents with optional filters"""
    try:
        query = db.query(Incident).order_by(Incident.timestamp.desc())
        
        if severity:
            query = query.filter(Incident.severity == severity)
        
        if threat_category:
            query = query.filter(Incident.threat_category == threat_category)
        
        incidents = query.limit(limit).all()
        
        return [IncidentSchema.model_validate(inc) for inc in incidents]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/incidents/{incident_id}", response_model=IncidentSchema)
async def get_incident(incident_id: int, db: Session = Depends(get_db)):
    """Get specific incident by ID"""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    
    return IncidentSchema.model_validate(incident)

@app.get("/api/events")
async def get_events(
    limit: int = 100,
    layer: Optional[str] = None,
    anomalies_only: bool = False,
    db: Session = Depends(get_db)
):
    """Get list of events with optional filters"""
    try:
        query = db.query(Event).order_by(Event.timestamp.desc())
        
        if layer:
            query = query.filter(Event.layer == layer)
        
        if anomalies_only:
            query = query.filter(Event.is_anomaly == True)
        
        events = query.limit(limit).all()
        
        return [{
            "id": e.id,
            "timestamp": e.timestamp.isoformat(),
            "layer": e.layer,
            "source_ip": e.source_ip,
            "dest_ip": e.dest_ip,
            "user": e.user,
            "action": e.action,
            "anomaly_score": e.anomaly_score,
            "threat_category": e.threat_category,
            "is_anomaly": e.is_anomaly
        } for e in events]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/ingest")
async def ingest_event(event: RawEvent, background_tasks: BackgroundTasks):
    """Ingest a single raw event"""
    try:
        redis_queue.publish_raw_event(event)
        return {
            "status": "success",
            "message": "Event ingested successfully",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/ingest/batch")
async def ingest_batch(events: List[RawEvent], background_tasks: BackgroundTasks):
    """Ingest batch of raw events"""
    try:
        for event in events:
            redis_queue.publish_raw_event(event)
        
        return {
            "status": "success",
            "message": f"{len(events)} events ingested successfully",
            "count": len(events),
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/simulate/{scenario}")
async def simulate_attack(scenario: str, background_tasks: BackgroundTasks):
    """Simulate attack scenarios for demo"""
    valid_scenarios = ["brute_force", "c2_beacon", "lateral_movement", "data_exfiltration", "mixed"]
    
    if scenario not in valid_scenarios:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid scenario. Must be one of: {', '.join(valid_scenarios)}"
        )
    
    try:
        # Generate attack scenario
        if scenario == "mixed":
            events = log_generator.generate_mixed_traffic(
                normal_count=50,
                attack_scenario=None
            )
        else:
            events = log_generator.generate_mixed_traffic(
                normal_count=50,
                attack_scenario=scenario
            )
        
        # Ingest events
        for event in events:
            redis_queue.publish_raw_event(event)
        
        return {
            "status": "success",
            "scenario": scenario,
            "events_generated": len(events),
            "message": f"Simulated {scenario} attack with {len(events)} events",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/train")
async def train_models(background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """Train ML models on existing data"""
    try:
        # Generate training data
        print("Generating training data...")
        training_events = []
        labels = []
        
        # Generate normal traffic
        for _ in range(200):
            training_events.append(log_generator.generate_normal_network())
            labels.append("normal")
            training_events.append(log_generator.generate_normal_endpoint())
            labels.append("normal")
            training_events.append(log_generator.generate_normal_application())
            labels.append("normal")
        
        # Generate attack samples
        attacker_ip = "203.0.113.50"
        target_ip = "192.168.1.100"
        
        # Brute force
        bf_events = log_generator.generate_brute_force_attack(attacker_ip, target_ip, count=10)
        training_events.extend(bf_events)
        labels.extend(["brute_force"] * len(bf_events))
        
        # C2 beacon
        c2_events = log_generator.generate_c2_beacon("192.168.1.50", "185.220.101.5", count=10)
        training_events.extend(c2_events)
        labels.extend(["c2_beacon"] * len(c2_events))
        
        # Lateral movement
        lm_events = log_generator.generate_lateral_movement("192.168.1.30", ["192.168.1.31", "192.168.1.32"])
        training_events.extend(lm_events)
        labels.extend(["lateral_movement"] * len(lm_events))
        
        # Data exfiltration
        de_events = log_generator.generate_data_exfiltration("192.168.1.40", "198.51.100.10")
        training_events.extend(de_events)
        labels.extend(["data_exfiltration"] * len(de_events))
        
        # Normalize events
        from schemas import NormalizedEvent, LayerType
        normalized_events = []
        for event in training_events:
            normalized = NormalizedEvent(
                timestamp=event.timestamp,
                layer=event.layer,
                source_ip=event.source_ip,
                dest_ip=event.dest_ip,
                user=event.user,
                action=event.action or "unknown",
                raw_data=event.raw_data or {}
            )
            normalized_events.append(normalized)
        
        # Train detector
        print("Training models...")
        detector = ThreatDetector()
        detector.train(normalized_events, labels)
        
        # Save model
        detector.save_model("../ml_models/threat_detector.pkl")
        
        # Update pipeline detector
        pipeline.detector = detector
        
        return {
            "status": "success",
            "message": "Models trained successfully",
            "training_samples": len(training_events),
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/timeline")
async def get_timeline(hours: int = 24, db: Session = Depends(get_db)):
    """Get incident timeline for dashboard"""
    try:
        cutoff_time = datetime.utcnow() - timedelta(hours=hours)
        
        incidents = db.query(Incident).filter(
            Incident.timestamp >= cutoff_time
        ).order_by(Incident.timestamp.asc()).all()
        
        # Group by hour
        timeline = {}
        for incident in incidents:
            hour_key = incident.timestamp.strftime("%Y-%m-%d %H:00")
            if hour_key not in timeline:
                timeline[hour_key] = {
                    "timestamp": hour_key,
                    "total": 0,
                    "critical": 0,
                    "high": 0,
                    "medium": 0,
                    "low": 0
                }
            
            timeline[hour_key]["total"] += 1
            timeline[hour_key][incident.severity.lower()] += 1
        
        return {
            "timeline": list(timeline.values()),
            "total_incidents": len(incidents)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/incidents/{incident_id}")
async def delete_incident(incident_id: int, db: Session = Depends(get_db)):
    """Delete an incident"""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    
    db.delete(incident)
    db.commit()
    
    return {"status": "success", "message": "Incident deleted"}

@app.put("/api/incidents/{incident_id}/status")
async def update_incident_status(
    incident_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    """Update incident status"""
    valid_statuses = ["open", "investigating", "resolved"]
    
    if status not in valid_statuses:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status. Must be one of: {', '.join(valid_statuses)}"
        )
    
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    
    incident.status = status
    db.commit()
    
    return {
        "status": "success",
        "message": f"Incident status updated to {status}",
        "incident_id": incident_id
    }

@app.post("/api/clear")
async def clear_data(db: Session = Depends(get_db)):
    """Clear all data (for testing)"""
    try:
        # Clear database
        db.query(Event).delete()
        db.query(Incident).delete()
        db.commit()
        
        # Clear Redis streams
        redis_queue.clear_streams()
        
        return {
            "status": "success",
            "message": "All data cleared"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
