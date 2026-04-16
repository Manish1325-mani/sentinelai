import redis
import json
from typing import Optional, List
from schemas import RawEvent, NormalizedEvent, DetectedEvent
from config import settings
import asyncio

class RedisQueue:
    def __init__(self):
        self.redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)
        self.raw_stream = "sentinelai:raw_events"
        self.normalized_stream = "sentinelai:normalized_events"
        self.detected_stream = "sentinelai:detected_events"
        self.incident_stream = "sentinelai:incidents"
        
    def publish_raw_event(self, event: RawEvent) -> str:
        """Publish raw event to Redis stream"""
        event_data = event.model_dump(mode='json')
        # Convert timestamp to string if it's a datetime object
        if 'timestamp' in event_data and hasattr(event_data['timestamp'], 'isoformat'):
            event_data['timestamp'] = event_data['timestamp'].isoformat()
        elif 'timestamp' in event_data and isinstance(event_data['timestamp'], str):
            # Already a string, keep it
            pass
        else:
            event_data['timestamp'] = None
        
        message_id = self.redis_client.xadd(
            self.raw_stream,
            {"data": json.dumps(event_data)}
        )
        return message_id
    
    def publish_normalized_event(self, event: NormalizedEvent) -> str:
        """Publish normalized event to Redis stream"""
        event_data = event.model_dump(mode='json')
        if hasattr(event_data['timestamp'], 'isoformat'):
            event_data['timestamp'] = event_data['timestamp'].isoformat()
        elif not isinstance(event_data['timestamp'], str):
            event_data['timestamp'] = str(event_data['timestamp'])
        
        message_id = self.redis_client.xadd(
            self.normalized_stream,
            {"data": json.dumps(event_data)}
        )
        return message_id
    
    def publish_detected_event(self, event: DetectedEvent) -> str:
        """Publish detected event to Redis stream"""
        event_data = event.model_dump(mode='json')
        if hasattr(event_data['timestamp'], 'isoformat'):
            event_data['timestamp'] = event_data['timestamp'].isoformat()
        elif not isinstance(event_data['timestamp'], str):
            event_data['timestamp'] = str(event_data['timestamp'])
        
        message_id = self.redis_client.xadd(
            self.detected_stream,
            {"data": json.dumps(event_data)}
        )
        return message_id
    
    def publish_incident(self, incident: dict) -> str:
        """Publish incident to Redis stream"""
        if 'timestamp' in incident:
            incident['timestamp'] = incident['timestamp'].isoformat() if hasattr(incident['timestamp'], 'isoformat') else incident['timestamp']
        
        message_id = self.redis_client.xadd(
            self.incident_stream,
            {"data": json.dumps(incident)}
        )
        return message_id
    
    def consume_raw_events(self, consumer_group: str = "normalizers", consumer_name: str = "normalizer-1", count: int = 10, block: int = 1000):
        """Consume raw events from stream"""
        try:
            # Create consumer group if not exists
            try:
                self.redis_client.xgroup_create(self.raw_stream, consumer_group, id='0', mkstream=True)
            except redis.exceptions.ResponseError:
                pass  # Group already exists
            
            # Read from stream
            messages = self.redis_client.xreadgroup(
                consumer_group,
                consumer_name,
                {self.raw_stream: '>'},
                count=count,
                block=block
            )
            
            events = []
            for stream, message_list in messages:
                for message_id, data in message_list:
                    event_data = json.loads(data['data'])
                    events.append((message_id, event_data))
            
            return events
        except Exception as e:
            print(f"Error consuming raw events: {e}")
            return []
    
    def consume_normalized_events(self, consumer_group: str = "detectors", consumer_name: str = "detector-1", count: int = 10, block: int = 1000):
        """Consume normalized events from stream"""
        try:
            try:
                self.redis_client.xgroup_create(self.normalized_stream, consumer_group, id='0', mkstream=True)
            except redis.exceptions.ResponseError:
                pass
            
            messages = self.redis_client.xreadgroup(
                consumer_group,
                consumer_name,
                {self.normalized_stream: '>'},
                count=count,
                block=block
            )
            
            events = []
            for stream, message_list in messages:
                for message_id, data in message_list:
                    event_data = json.loads(data['data'])
                    events.append((message_id, event_data))
            
            return events
        except Exception as e:
            print(f"Error consuming normalized events: {e}")
            return []
    
    def consume_detected_events(self, consumer_group: str = "correlators", consumer_name: str = "correlator-1", count: int = 10, block: int = 1000):
        """Consume detected events from stream"""
        try:
            try:
                self.redis_client.xgroup_create(self.detected_stream, consumer_group, id='0', mkstream=True)
            except redis.exceptions.ResponseError:
                pass
            
            messages = self.redis_client.xreadgroup(
                consumer_group,
                consumer_name,
                {self.detected_stream: '>'},
                count=count,
                block=block
            )
            
            events = []
            for stream, message_list in messages:
                for message_id, data in message_list:
                    event_data = json.loads(data['data'])
                    events.append((message_id, event_data))
            
            return events
        except Exception as e:
            print(f"Error consuming detected events: {e}")
            return []
    
    def ack_message(self, stream: str, consumer_group: str, message_id: str):
        """Acknowledge message processing"""
        try:
            self.redis_client.xack(stream, consumer_group, message_id)
        except Exception as e:
            print(f"Error acknowledging message: {e}")
    
    def get_stream_length(self, stream: str) -> int:
        """Get number of messages in stream"""
        try:
            return self.redis_client.xlen(stream)
        except Exception as e:
            print(f"Error getting stream length: {e}")
            return 0
    
    def clear_streams(self):
        """Clear all streams (for testing)"""
        try:
            self.redis_client.delete(self.raw_stream)
            self.redis_client.delete(self.normalized_stream)
            self.redis_client.delete(self.detected_stream)
            self.redis_client.delete(self.incident_stream)
        except Exception as e:
            print(f"Error clearing streams: {e}")
