from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class LayerType(str, Enum):
    NETWORK = "network"
    ENDPOINT = "endpoint"
    APPLICATION = "application"

class ThreatCategory(str, Enum):
    BRUTE_FORCE = "brute_force"
    LATERAL_MOVEMENT = "lateral_movement"
    DATA_EXFILTRATION = "data_exfiltration"
    C2_BEACON = "c2_beacon"
    UNKNOWN = "unknown"

class Severity(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"

class RawEvent(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    layer: LayerType
    source_ip: str
    dest_ip: Optional[str] = None
    source_port: Optional[int] = None
    dest_port: Optional[int] = None
    protocol: Optional[str] = None
    bytes_sent: Optional[int] = None
    user: Optional[str] = None
    process: Optional[str] = None
    action: Optional[str] = None
    http_method: Optional[str] = None
    http_status: Optional[int] = None
    user_agent: Optional[str] = None
    payload_size: Optional[int] = None
    raw_data: Optional[Dict[str, Any]] = {}

class NormalizedEvent(BaseModel):
    timestamp: datetime
    layer: LayerType
    source_ip: str
    dest_ip: Optional[str]
    user: Optional[str]
    action: str
    raw_data: Dict[str, Any]
    
class DetectedEvent(NormalizedEvent):
    anomaly_score: float
    is_anomaly: bool
    threat_category: ThreatCategory
    features: Dict[str, float]

class IncidentSchema(BaseModel):
    id: Optional[int] = None
    timestamp: datetime
    source_ip: str
    threat_category: ThreatCategory
    severity: Severity
    confidence: float
    layers_involved: List[str]
    event_ids: List[int]
    mitre_attack: List[Dict[str, str]]
    narrative: str
    remediation: str
    status: str = "open"
    
    class Config:
        from_attributes = True
