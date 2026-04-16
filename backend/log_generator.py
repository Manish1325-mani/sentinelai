import random
from datetime import datetime, timedelta
from faker import Faker
from typing import List, Dict
from schemas import RawEvent, LayerType
import json

fake = Faker()

class LogGenerator:
    def __init__(self):
        self.internal_ips = [f"192.168.1.{i}" for i in range(10, 50)]
        self.external_ips = [fake.ipv4() for _ in range(20)]
        self.c2_servers = ["185.220.101.5", "45.142.212.61", "198.98.57.207"]
        self.users = ["admin", "jdoe", "asmith", "bwilson", "mjones"]
        self.processes = ["chrome.exe", "powershell.exe", "cmd.exe", "python.exe", "svchost.exe"]
        
    def generate_normal_network(self) -> RawEvent:
        return RawEvent(
            timestamp=datetime.utcnow(),
            layer=LayerType.NETWORK,
            source_ip=random.choice(self.internal_ips),
            dest_ip=random.choice(self.external_ips),
            source_port=random.randint(49152, 65535),
            dest_port=random.choice([80, 443, 8080]),
            protocol="TCP",
            bytes_sent=random.randint(100, 5000),
            raw_data={"flow_duration": random.randint(1, 300)}
        )
    
    def generate_normal_endpoint(self) -> RawEvent:
        return RawEvent(
            timestamp=datetime.utcnow(),
            layer=LayerType.ENDPOINT,
            source_ip=random.choice(self.internal_ips),
            user=random.choice(self.users),
            process=random.choice(self.processes),
            action="process_start",
            raw_data={"pid": random.randint(1000, 9999), "parent_pid": random.randint(100, 999)}
        )
    
    def generate_normal_application(self) -> RawEvent:
        return RawEvent(
            timestamp=datetime.utcnow(),
            layer=LayerType.APPLICATION,
            source_ip=random.choice(self.internal_ips),
            dest_ip=random.choice(self.external_ips),
            http_method=random.choice(["GET", "POST"]),
            http_status=random.choice([200, 201, 304]),
            user_agent="Mozilla/5.0",
            payload_size=random.randint(100, 2000),
            raw_data={"endpoint": "/api/data"}
        )
    
    # Attack Scenarios
    def generate_brute_force_attack(self, attacker_ip: str, target_ip: str, count: int = 20) -> List[RawEvent]:
        events = []
        base_time = datetime.utcnow()
        
        for i in range(count):
            # Network layer - multiple failed auth attempts
            events.append(RawEvent(
                timestamp=base_time + timedelta(seconds=i*2),
                layer=LayerType.NETWORK,
                source_ip=attacker_ip,
                dest_ip=target_ip,
                source_port=random.randint(49152, 65535),
                dest_port=22,
                protocol="TCP",
                bytes_sent=random.randint(50, 200),
                raw_data={"connection_state": "failed"}
            ))
            
            # Application layer - failed login attempts
            events.append(RawEvent(
                timestamp=base_time + timedelta(seconds=i*2),
                layer=LayerType.APPLICATION,
                source_ip=attacker_ip,
                dest_ip=target_ip,
                http_method="POST",
                http_status=401,
                user_agent="python-requests/2.28.0",
                payload_size=random.randint(100, 300),
                raw_data={"endpoint": "/api/login", "auth_result": "failed"}
            ))
        
        return events
    
    def generate_c2_beacon(self, infected_ip: str, c2_server: str, count: int = 15) -> List[RawEvent]:
        events = []
        base_time = datetime.utcnow()
        
        for i in range(count):
            # Network layer - periodic beacons (30-second intervals)
            events.append(RawEvent(
                timestamp=base_time + timedelta(seconds=i*30),
                layer=LayerType.NETWORK,
                source_ip=infected_ip,
                dest_ip=c2_server,
                source_port=random.randint(49152, 65535),
                dest_port=443,
                protocol="TCP",
                bytes_sent=random.randint(100, 500),
                raw_data={"flow_duration": random.randint(1, 5), "periodic": True}
            ))
            
            # Application layer - HTTPS beacons
            events.append(RawEvent(
                timestamp=base_time + timedelta(seconds=i*30),
                layer=LayerType.APPLICATION,
                source_ip=infected_ip,
                dest_ip=c2_server,
                http_method="POST",
                http_status=200,
                user_agent="",
                payload_size=random.randint(50, 200),
                raw_data={"endpoint": "/update", "encrypted": True}
            ))
        
        return events
    
    def generate_lateral_movement(self, attacker_ip: str, target_ips: List[str]) -> List[RawEvent]:
        events = []
        base_time = datetime.utcnow()
        
        for i, target in enumerate(target_ips):
            # Network layer - SMB/RDP connections
            events.append(RawEvent(
                timestamp=base_time + timedelta(minutes=i*5),
                layer=LayerType.NETWORK,
                source_ip=attacker_ip,
                dest_ip=target,
                source_port=random.randint(49152, 65535),
                dest_port=random.choice([445, 3389]),
                protocol="TCP",
                bytes_sent=random.randint(1000, 5000),
                raw_data={"service": "smb" if random.random() > 0.5 else "rdp"}
            ))
            
            # Endpoint layer - remote process execution
            events.append(RawEvent(
                timestamp=base_time + timedelta(minutes=i*5, seconds=30),
                layer=LayerType.ENDPOINT,
                source_ip=target,
                user="SYSTEM",
                process="powershell.exe",
                action="remote_execution",
                raw_data={"parent_process": "services.exe", "command_line": "Invoke-Command"}
            ))
        
        return events
    
    def generate_data_exfiltration(self, source_ip: str, dest_ip: str) -> List[RawEvent]:
        events = []
        base_time = datetime.utcnow()
        
        # Endpoint layer - large file access
        events.append(RawEvent(
            timestamp=base_time,
            layer=LayerType.ENDPOINT,
            source_ip=source_ip,
            user="admin",
            process="python.exe",
            action="file_read",
            raw_data={"file_path": "C:\\sensitive\\customer_data.db", "file_size": 524288000}
        ))
        
        # Network layer - large data transfer
        for i in range(10):
            events.append(RawEvent(
                timestamp=base_time + timedelta(seconds=i*10),
                layer=LayerType.NETWORK,
                source_ip=source_ip,
                dest_ip=dest_ip,
                source_port=random.randint(49152, 65535),
                dest_port=443,
                protocol="TCP",
                bytes_sent=random.randint(50000000, 100000000),
                raw_data={"flow_duration": random.randint(60, 300)}
            ))
        
        # Application layer - upload to external service
        events.append(RawEvent(
            timestamp=base_time + timedelta(minutes=2),
            layer=LayerType.APPLICATION,
            source_ip=source_ip,
            dest_ip=dest_ip,
            http_method="POST",
            http_status=200,
            user_agent="curl/7.68.0",
            payload_size=524288000,
            raw_data={"endpoint": "/upload", "content_type": "application/octet-stream"}
        ))
        
        return events
    
    def generate_mixed_traffic(self, normal_count: int = 100, attack_scenario: str = None) -> List[RawEvent]:
        events = []
        
        # Generate normal traffic
        for _ in range(normal_count):
            event_type = random.choice(["network", "endpoint", "application"])
            if event_type == "network":
                events.append(self.generate_normal_network())
            elif event_type == "endpoint":
                events.append(self.generate_normal_endpoint())
            else:
                events.append(self.generate_normal_application())
        
        # Inject attack scenario
        if attack_scenario == "brute_force":
            attacker = random.choice(self.external_ips)
            target = random.choice(self.internal_ips)
            events.extend(self.generate_brute_force_attack(attacker, target))
        
        elif attack_scenario == "c2_beacon":
            infected = random.choice(self.internal_ips)
            c2 = random.choice(self.c2_servers)
            events.extend(self.generate_c2_beacon(infected, c2))
        
        elif attack_scenario == "lateral_movement":
            attacker = random.choice(self.internal_ips)
            targets = random.sample(self.internal_ips, 3)
            events.extend(self.generate_lateral_movement(attacker, targets))
        
        elif attack_scenario == "data_exfiltration":
            source = random.choice(self.internal_ips)
            dest = random.choice(self.external_ips)
            events.extend(self.generate_data_exfiltration(source, dest))
        
        # Sort by timestamp
        events.sort(key=lambda x: x.timestamp)
        return events
