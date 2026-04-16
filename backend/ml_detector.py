import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from typing import Dict, List, Tuple
import pickle
import os
from schemas import NormalizedEvent, DetectedEvent, ThreatCategory, LayerType
from datetime import datetime, timedelta
from collections import defaultdict

class ThreatDetector:
    def __init__(self):
        self.isolation_forest = IsolationForest(
            contamination=0.15,
            random_state=42,
            n_estimators=100
        )
        self.random_forest = RandomForestClassifier(
            n_estimators=200,
            max_depth=20,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_cache = defaultdict(list)
        
    def extract_features(self, event: NormalizedEvent) -> Dict[str, float]:
        """Extract numerical features from normalized event"""
        features = {}
        
        # Time-based features
        features['hour'] = event.timestamp.hour
        features['day_of_week'] = event.timestamp.weekday()
        features['is_business_hours'] = 1.0 if 9 <= event.timestamp.hour <= 17 else 0.0
        
        # Layer encoding
        features['layer_network'] = 1.0 if event.layer == LayerType.NETWORK else 0.0
        features['layer_endpoint'] = 1.0 if event.layer == LayerType.ENDPOINT else 0.0
        features['layer_application'] = 1.0 if event.layer == LayerType.APPLICATION else 0.0
        
        # IP-based features
        source_ip_parts = event.source_ip.split('.')
        features['src_ip_first_octet'] = float(source_ip_parts[0]) if len(source_ip_parts) == 4 else 0.0
        features['is_internal_src'] = 1.0 if event.source_ip.startswith('192.168') or event.source_ip.startswith('10.') else 0.0
        
        if event.dest_ip:
            features['is_internal_dst'] = 1.0 if event.dest_ip.startswith('192.168') or event.dest_ip.startswith('10.') else 0.0
        else:
            features['is_internal_dst'] = 0.0
        
        # Raw data features
        raw = event.raw_data or {}
        features['bytes_sent'] = float(raw.get('bytes_sent', 0))
        features['payload_size'] = float(raw.get('payload_size', 0))
        features['flow_duration'] = float(raw.get('flow_duration', 0))
        features['dest_port'] = float(raw.get('dest_port', 0))
        features['source_port'] = float(raw.get('source_port', 0))
        
        # HTTP-specific features
        features['http_status'] = float(raw.get('http_status', 0))
        features['is_http_error'] = 1.0 if raw.get('http_status', 0) >= 400 else 0.0
        
        # Behavioral features (requires caching)
        self._update_behavioral_features(event, features)
        
        return features
    
    def _update_behavioral_features(self, event: NormalizedEvent, features: Dict[str, float]):
        """Calculate behavioral features based on recent history"""
        cache_key = event.source_ip
        current_time = event.timestamp
        
        # Clean old entries (older than 5 minutes)
        cutoff_time = current_time - timedelta(minutes=5)
        self.feature_cache[cache_key] = [
            e for e in self.feature_cache[cache_key] 
            if e['timestamp'] > cutoff_time
        ]
        
        # Calculate rate features
        recent_events = self.feature_cache[cache_key]
        features['event_rate_1min'] = len([e for e in recent_events if e['timestamp'] > current_time - timedelta(minutes=1)])
        features['event_rate_5min'] = len(recent_events)
        
        # Calculate unique destinations
        unique_dests = len(set(e.get('dest_ip') for e in recent_events if e.get('dest_ip')))
        features['unique_destinations'] = float(unique_dests)
        
        # Calculate periodicity (for C2 beacon detection)
        if len(recent_events) >= 3:
            timestamps = sorted([e['timestamp'] for e in recent_events])
            intervals = [(timestamps[i+1] - timestamps[i]).total_seconds() for i in range(len(timestamps)-1)]
            if intervals:
                features['interval_mean'] = np.mean(intervals)
                features['interval_std'] = np.std(intervals)
                features['interval_regularity'] = 1.0 / (features['interval_std'] + 1.0)  # High regularity = low std
        else:
            features['interval_mean'] = 0.0
            features['interval_std'] = 0.0
            features['interval_regularity'] = 0.0
        
        # Add current event to cache
        self.feature_cache[cache_key].append({
            'timestamp': current_time,
            'dest_ip': event.dest_ip,
            'layer': event.layer.value
        })
    
    def train(self, training_events: List[NormalizedEvent], labels: List[str] = None):
        """Train both anomaly detector and classifier"""
        features_list = [self.extract_features(event) for event in training_events]
        X = pd.DataFrame(features_list).fillna(0)
        
        # Train Isolation Forest (unsupervised)
        self.scaler.fit(X)
        X_scaled = self.scaler.transform(X)
        self.isolation_forest.fit(X_scaled)
        
        # Train Random Forest (supervised) if labels provided
        if labels:
            label_map = {
                'brute_force': 0,
                'c2_beacon': 1,
                'lateral_movement': 2,
                'data_exfiltration': 3,
                'normal': 4
            }
            y = [label_map.get(label, 4) for label in labels]
            self.random_forest.fit(X_scaled, y)
        
        self.is_trained = True
    
    def detect(self, event: NormalizedEvent) -> DetectedEvent:
        """Detect threats in a single event"""
        features = self.extract_features(event)
        X = pd.DataFrame([features]).fillna(0)
        
        if self.is_trained:
            X_scaled = self.scaler.transform(X)
            
            # Anomaly detection
            anomaly_pred = self.isolation_forest.predict(X_scaled)[0]
            anomaly_score = -self.isolation_forest.score_samples(X_scaled)[0]
            is_anomaly = anomaly_pred == -1
            
            # Threat classification
            if is_anomaly:
                threat_proba = self.random_forest.predict_proba(X_scaled)[0]
                threat_class = self.random_forest.predict(X_scaled)[0]
                
                threat_map = {
                    0: ThreatCategory.BRUTE_FORCE,
                    1: ThreatCategory.C2_BEACON,
                    2: ThreatCategory.LATERAL_MOVEMENT,
                    3: ThreatCategory.DATA_EXFILTRATION,
                    4: ThreatCategory.UNKNOWN
                }
                threat_category = threat_map.get(threat_class, ThreatCategory.UNKNOWN)
            else:
                threat_category = ThreatCategory.UNKNOWN
                anomaly_score = 0.0
        else:
            # Rule-based detection if not trained
            is_anomaly, threat_category, anomaly_score = self._rule_based_detection(features)
        
        return DetectedEvent(
            timestamp=event.timestamp,
            layer=event.layer,
            source_ip=event.source_ip,
            dest_ip=event.dest_ip,
            user=event.user,
            action=event.action,
            raw_data=event.raw_data,
            anomaly_score=float(anomaly_score),
            is_anomaly=is_anomaly,
            threat_category=threat_category,
            features=features
        )
    
    def _rule_based_detection(self, features: Dict[str, float]) -> Tuple[bool, ThreatCategory, float]:
        """Fallback rule-based detection"""
        score = 0.0
        threat = ThreatCategory.UNKNOWN
        
        # Brute force detection
        if features['event_rate_1min'] > 10 and features['is_http_error'] > 0:
            score = 0.8
            threat = ThreatCategory.BRUTE_FORCE
        
        # C2 beacon detection
        elif features['interval_regularity'] > 0.9 and features['event_rate_5min'] > 5:
            score = 0.85
            threat = ThreatCategory.C2_BEACON
        
        # Data exfiltration detection
        elif features['bytes_sent'] > 10000000 or features['payload_size'] > 10000000:
            score = 0.75
            threat = ThreatCategory.DATA_EXFILTRATION
        
        # Lateral movement detection
        elif features['unique_destinations'] > 5 and features['dest_port'] in [445, 3389]:
            score = 0.7
            threat = ThreatCategory.LATERAL_MOVEMENT
        
        is_anomaly = score > 0.5
        return is_anomaly, threat, score
    
    def save_model(self, path: str):
        """Save trained models"""
        model_data = {
            'isolation_forest': self.isolation_forest,
            'random_forest': self.random_forest,
            'scaler': self.scaler,
            'is_trained': self.is_trained
        }
        with open(path, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load_model(self, path: str):
        """Load trained models"""
        if os.path.exists(path):
            with open(path, 'rb') as f:
                model_data = pickle.load(f)
            self.isolation_forest = model_data['isolation_forest']
            self.random_forest = model_data['random_forest']
            self.scaler = model_data['scaler']
            self.is_trained = model_data['is_trained']
