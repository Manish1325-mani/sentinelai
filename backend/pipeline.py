import asyncio
from datetime import datetime
from typing import List
from schemas import RawEvent, NormalizedEvent, DetectedEvent, LayerType
from redis_queue import RedisQueue
from ml_detector import ThreatDetector
from correlation_engine import CorrelationEngine
from llm_explainer import LLMExplainer
from database import SessionLocal, Event, Incident
import json

class EventPipeline:
    def __init__(self):
        self.queue = RedisQueue()
        self.detector = ThreatDetector()
        self.correlator = CorrelationEngine()
        self.explainer = LLMExplainer()
        self.running = False
        
    async def start(self):
        """Start all pipeline workers"""
        self.running = True
        
        # Start workers
        tasks = [
            asyncio.create_task(self.normalizer_worker()),
            asyncio.create_task(self.detector_worker()),
            asyncio.create_task(self.correlator_worker())
        ]
        
        await asyncio.gather(*tasks)
    
    async def stop(self):
        """Stop pipeline"""
        self.running = False
    
    async def normalizer_worker(self):
        """Worker that normalizes raw events"""
        print("Normalizer worker started")
        
        while self.running:
            try:
                # Consume raw events
                messages = self.queue.consume_raw_events(count=100, block=1000)
                
                for message_id, event_data in messages:
                    try:
                        # Normalize event
                        normalized = self.normalize_event(event_data)
                        
                        # Publish to next stage
                        self.queue.publish_normalized_event(normalized)
                        
                        # Acknowledge
                        self.queue.ack_message(self.queue.raw_stream, "normalizers", message_id)
                    except Exception as e:
                        print(f"Normalizer error processing event: {e}")
                        print(f"Event data: {event_data}")
                        # Acknowledge even if failed to prevent reprocessing
                        self.queue.ack_message(self.queue.raw_stream, "normalizers", message_id)
                
                await asyncio.sleep(0.1)
            except Exception as e:
                print(f"Normalizer worker error: {e}")
                await asyncio.sleep(1)
    
    async def detector_worker(self):
        """Worker that detects threats"""
        print("Detector worker started")
        
        while self.running:
            try:
                # Consume normalized events
                messages = self.queue.consume_normalized_events(count=100, block=1000)
                
                for message_id, event_data in messages:
                    # Parse event
                    event_data['timestamp'] = datetime.fromisoformat(event_data['timestamp'])
                    normalized = NormalizedEvent(**event_data)
                    
                    # Detect threats
                    detected = self.detector.detect(normalized)
                    
                    # Save to database if anomaly
                    if detected.is_anomaly:
                        self.save_event_to_db(detected)
                    
                    # Publish to next stage
                    self.queue.publish_detected_event(detected)
                    
                    # Acknowledge
                    self.queue.ack_message(self.queue.normalized_stream, "detectors", message_id)
                
                await asyncio.sleep(0.1)
            except Exception as e:
                print(f"Detector error: {e}")
                await asyncio.sleep(1)
    
    async def correlator_worker(self):
        """Worker that correlates events and creates incidents"""
        print("Correlator worker started")
        
        while self.running:
            try:
                # Consume detected events
                messages = self.queue.consume_detected_events(count=100, block=1000)
                
                for message_id, event_data in messages:
                    # Parse event
                    event_data['timestamp'] = datetime.fromisoformat(event_data['timestamp'])
                    detected = DetectedEvent(**event_data)
                    
                    # Add to correlation engine
                    self.correlator.add_event(detected)
                    
                    # Check for incidents
                    if detected.is_anomaly:
                        incidents = self.correlator.correlate(detected.source_ip)
                        
                        for incident in incidents:
                            # Get context for LLM
                            events = self.correlator.event_buffer.get(incident.source_ip, [])
                            context = self.correlator.get_incident_context(incident, events)
                            
                            # Generate narrative and remediation
                            incident.narrative = self.explainer.generate_narrative(incident, context)
                            incident.remediation = self.explainer.generate_remediation(incident, context)
                            
                            # Save to database
                            self.save_incident_to_db(incident)
                            
                            # Publish incident
                            incident_data = incident.model_dump(mode='json')
                            self.queue.publish_incident(incident_data)
                    
                    # Acknowledge
                    self.queue.ack_message(self.queue.detected_stream, "correlators", message_id)
                
                await asyncio.sleep(0.1)
            except Exception as e:
                print(f"Correlator error: {e}")
                await asyncio.sleep(1)
    
    def normalize_event(self, raw_data: dict) -> NormalizedEvent:
        """Normalize raw event to unified schema"""
        # Parse timestamp
        if isinstance(raw_data.get('timestamp'), str):
            timestamp = datetime.fromisoformat(raw_data['timestamp'])
        elif raw_data.get('timestamp'):
            timestamp = raw_data['timestamp']
        else:
            timestamp = datetime.utcnow()
        
        # Build raw_data dict with all extra fields
        normalized_raw_data = raw_data.get('raw_data', {})
        
        # Add layer-specific data to raw_data
        for key in ['source_port', 'dest_port', 'bytes_sent', 'http_status', 'payload_size', 
                    'protocol', 'http_method', 'user_agent', 'process', 'flow_duration']:
            if key in raw_data and raw_data[key] is not None:
                normalized_raw_data[key] = raw_data[key]
        
        # Extract common fields
        normalized = NormalizedEvent(
            timestamp=timestamp,
            layer=LayerType(raw_data['layer']),
            source_ip=raw_data['source_ip'],
            dest_ip=raw_data.get('dest_ip'),
            user=raw_data.get('user'),
            action=raw_data.get('action') or 'unknown',
            raw_data=normalized_raw_data
        )
        
        return normalized
    
    def save_event_to_db(self, event: DetectedEvent):
        """Save detected event to database"""
        try:
            db = SessionLocal()
            db_event = Event(
                timestamp=event.timestamp,
                layer=event.layer.value,
                source_ip=event.source_ip,
                dest_ip=event.dest_ip,
                user=event.user,
                action=event.action,
                raw_data=event.raw_data,
                anomaly_score=event.anomaly_score,
                threat_category=event.threat_category.value,
                is_anomaly=event.is_anomaly
            )
            db.add(db_event)
            db.commit()
            db.close()
        except Exception as e:
            print(f"Error saving event to DB: {e}")
    
    def save_incident_to_db(self, incident):
        """Save incident to database"""
        try:
            db = SessionLocal()
            db_incident = Incident(
                timestamp=incident.timestamp,
                source_ip=incident.source_ip,
                threat_category=incident.threat_category.value,
                severity=incident.severity.value,
                confidence=incident.confidence,
                layers_involved=incident.layers_involved,
                event_ids=incident.event_ids,
                mitre_attack=incident.mitre_attack,
                narrative=incident.narrative,
                remediation=incident.remediation,
                status=incident.status
            )
            db.add(db_incident)
            db.commit()
            db.close()
        except Exception as e:
            print(f"Error saving incident to DB: {e}")
    
    def ingest_events(self, events: List[RawEvent]):
        """Ingest batch of raw events"""
        for event in events:
            self.queue.publish_raw_event(event)
