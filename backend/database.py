from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import settings

Base = declarative_base()

class Event(Base):
    __tablename__ = "events"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    layer = Column(String(50), index=True)  # network, endpoint, application
    source_ip = Column(String(45), index=True)
    dest_ip = Column(String(45))
    user = Column(String(100))
    action = Column(String(100))
    raw_data = Column(JSON)
    anomaly_score = Column(Float)
    threat_category = Column(String(50))
    is_anomaly = Column(Boolean, default=False)

class Incident(Base):
    __tablename__ = "incidents"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    source_ip = Column(String(45), index=True)
    threat_category = Column(String(50), index=True)
    severity = Column(String(20))  # Low, Medium, High, Critical
    confidence = Column(Float)
    layers_involved = Column(JSON)  # List of layers
    event_ids = Column(JSON)  # List of event IDs
    mitre_attack = Column(JSON)  # MITRE ATT&CK techniques
    narrative = Column(Text)
    remediation = Column(Text)
    status = Column(String(20), default="open")  # open, investigating, resolved

# Database setup
engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
