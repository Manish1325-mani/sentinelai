from typing import List, Dict, Set
from datetime import datetime, timedelta
from collections import defaultdict
from schemas import DetectedEvent, IncidentSchema, ThreatCategory, Severity
from config import settings

class CorrelationEngine:
    def __init__(self):
        self.time_window = settings.TIME_WINDOW_SECONDS
        self.event_buffer = defaultdict(list)
        self.mitre_mapping = {
            ThreatCategory.BRUTE_FORCE: [
                {"id": "T1110", "name": "Brute Force", "tactic": "Credential Access"}
            ],
            ThreatCategory.C2_BEACON: [
                {"id": "T1071.001", "name": "Application Layer Protocol: Web Protocols", "tactic": "Command and Control"},
                {"id": "T1573", "name": "Encrypted Channel", "tactic": "Command and Control"}
            ],
            ThreatCategory.LATERAL_MOVEMENT: [
                {"id": "T1021.002", "name": "Remote Services: SMB/Windows Admin Shares", "tactic": "Lateral Movement"},
                {"id": "T1021.001", "name": "Remote Services: Remote Desktop Protocol", "tactic": "Lateral Movement"}
            ],
            ThreatCategory.DATA_EXFILTRATION: [
                {"id": "T1041", "name": "Exfiltration Over C2 Channel", "tactic": "Exfiltration"},
                {"id": "T1048", "name": "Exfiltration Over Alternative Protocol", "tactic": "Exfiltration"}
            ]
        }
    
    def add_event(self, event: DetectedEvent):
        """Add event to correlation buffer"""
        if event.is_anomaly:
            key = event.source_ip
            self.event_buffer[key].append(event)
            self._cleanup_old_events(key, event.timestamp)
    
    def _cleanup_old_events(self, key: str, current_time: datetime):
        """Remove events outside time window"""
        cutoff_time = current_time - timedelta(seconds=self.time_window)
        self.event_buffer[key] = [
            e for e in self.event_buffer[key]
            if e.timestamp > cutoff_time
        ]
    
    def correlate(self, source_ip: str) -> List[IncidentSchema]:
        """Correlate events for a specific source IP"""
        events = self.event_buffer.get(source_ip, [])
        if not events:
            return []
        
        incidents = []
        
        # Group events by threat category
        threat_groups = defaultdict(list)
        for event in events:
            if event.threat_category != ThreatCategory.UNKNOWN:
                threat_groups[event.threat_category].append(event)
        
        # Create incidents for each threat category
        for threat_category, threat_events in threat_groups.items():
            if len(threat_events) >= 2:  # Minimum 2 events to create incident
                incident = self._create_incident(source_ip, threat_category, threat_events)
                incidents.append(incident)
        
        return incidents
    
    def _create_incident(self, source_ip: str, threat_category: ThreatCategory, events: List[DetectedEvent]) -> IncidentSchema:
        """Create incident from correlated events"""
        # Calculate layers involved
        layers_involved = list(set(e.layer.value for e in events))
        
        # Calculate confidence score
        base_confidence = sum(e.anomaly_score for e in events) / len(events)
        
        # Cross-layer bonus
        if len(layers_involved) > 1:
            confidence = min(base_confidence * settings.CROSS_LAYER_MULTIPLIER, 1.0)
        else:
            confidence = base_confidence
        
        # Determine severity
        severity = self._calculate_severity(confidence, len(layers_involved), threat_category)
        
        # Get MITRE ATT&CK mapping
        mitre_attack = self.mitre_mapping.get(threat_category, [])
        
        # Event IDs (placeholder - would be actual DB IDs)
        event_ids = list(range(len(events)))
        
        incident = IncidentSchema(
            timestamp=events[0].timestamp,
            source_ip=source_ip,
            threat_category=threat_category,
            severity=severity,
            confidence=confidence,
            layers_involved=layers_involved,
            event_ids=event_ids,
            mitre_attack=mitre_attack,
            narrative="",  # Will be filled by LLM
            remediation="",  # Will be filled by LLM
            status="open"
        )
        
        return incident
    
    def _calculate_severity(self, confidence: float, layer_count: int, threat_category: ThreatCategory) -> Severity:
        """Calculate incident severity"""
        # Base severity on threat category
        category_severity = {
            ThreatCategory.C2_BEACON: 3,
            ThreatCategory.DATA_EXFILTRATION: 3,
            ThreatCategory.LATERAL_MOVEMENT: 2,
            ThreatCategory.BRUTE_FORCE: 1
        }
        
        base_score = category_severity.get(threat_category, 1)
        
        # Adjust for confidence
        if confidence > 0.8:
            base_score += 1
        
        # Adjust for cross-layer correlation
        if layer_count >= 3:
            base_score += 2
        elif layer_count == 2:
            base_score += 1
        
        # Map to severity
        if base_score >= 5:
            return Severity.CRITICAL
        elif base_score >= 3:
            return Severity.HIGH
        elif base_score >= 2:
            return Severity.MEDIUM
        else:
            return Severity.LOW
    
    def get_incident_context(self, incident: IncidentSchema, events: List[DetectedEvent]) -> Dict:
        """Prepare context for LLM explanation"""
        context = {
            "source_ip": incident.source_ip,
            "threat_category": incident.threat_category.value,
            "severity": incident.severity.value,
            "confidence": incident.confidence,
            "layers_involved": incident.layers_involved,
            "event_count": len(events),
            "time_span": (events[-1].timestamp - events[0].timestamp).total_seconds(),
            "mitre_attack": incident.mitre_attack,
            "events_summary": []
        }
        
        # Summarize events
        for event in events[:10]:  # Limit to first 10 events
            event_summary = {
                "timestamp": event.timestamp.isoformat(),
                "layer": event.layer.value,
                "source_ip": event.source_ip,
                "dest_ip": event.dest_ip,
                "action": event.action,
                "anomaly_score": event.anomaly_score,
                "key_features": self._extract_key_features(event)
            }
            context["events_summary"].append(event_summary)
        
        return context
    
    def _extract_key_features(self, event: DetectedEvent) -> Dict:
        """Extract most relevant features for explanation"""
        features = event.features
        key_features = {}
        
        if features.get('event_rate_1min', 0) > 5:
            key_features['high_event_rate'] = features['event_rate_1min']
        
        if features.get('interval_regularity', 0) > 0.8:
            key_features['periodic_behavior'] = True
            key_features['interval_mean'] = features.get('interval_mean', 0)
        
        if features.get('bytes_sent', 0) > 1000000:
            key_features['large_data_transfer'] = features['bytes_sent']
        
        if features.get('unique_destinations', 0) > 3:
            key_features['multiple_destinations'] = features['unique_destinations']
        
        if features.get('is_http_error', 0) > 0:
            key_features['http_errors'] = True
        
        return key_features
