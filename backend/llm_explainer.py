import anthropic
from typing import Dict
from schemas import IncidentSchema
from config import settings
import json

class LLMExplainer:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY) if settings.ANTHROPIC_API_KEY else None
    
    def generate_narrative(self, incident: IncidentSchema, context: Dict) -> str:
        """Generate plain-English explanation of the incident"""
        if not self.client:
            return self._fallback_narrative(incident, context)
        
        prompt = self._build_narrative_prompt(incident, context)
        
        try:
            message = self.client.messages.create(
                model="claude-sonnet-3-5-20241022",
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text
        except Exception as e:
            print(f"LLM API error: {e}")
            return self._fallback_narrative(incident, context)
    
    def generate_remediation(self, incident: IncidentSchema, context: Dict) -> str:
        """Generate remediation playbook"""
        if not self.client:
            return self._fallback_remediation(incident)
        
        prompt = self._build_remediation_prompt(incident, context)
        
        try:
            message = self.client.messages.create(
                model="claude-sonnet-3-5-20241022",
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text
        except Exception as e:
            print(f"LLM API error: {e}")
            return self._fallback_remediation(incident)
    
    def _build_narrative_prompt(self, incident: IncidentSchema, context: Dict) -> str:
        """Build prompt for narrative generation"""
        prompt = f"""You are a senior SOC analyst. Analyze this security incident and provide a clear, concise explanation.

Incident Details:
- Source IP: {context['source_ip']}
- Threat Category: {context['threat_category']}
- Severity: {context['severity']}
- Confidence: {context['confidence']:.2f}
- Layers Involved: {', '.join(context['layers_involved'])}
- Event Count: {context['event_count']}
- Time Span: {context['time_span']:.0f} seconds
- MITRE ATT&CK: {', '.join([t['id'] + ' - ' + t['name'] for t in context['mitre_attack']])}

Event Summary:
{json.dumps(context['events_summary'], indent=2)}

Provide a 3-4 sentence narrative that:
1. Explains WHAT happened
2. Explains WHY this is suspicious (specific indicators)
3. States the confidence level and any caveats
4. Mentions if this could be a false positive

Keep it analyst-friendly and actionable."""
        
        return prompt
    
    def _build_remediation_prompt(self, incident: IncidentSchema, context: Dict) -> str:
        """Build prompt for remediation generation"""
        prompt = f"""You are a senior SOC analyst. Provide immediate remediation steps for this incident.

Incident: {context['threat_category']} from {context['source_ip']}
Severity: {context['severity']}
MITRE ATT&CK: {', '.join([t['id'] for t in context['mitre_attack']])}

Provide a numbered list of 4-6 immediate actions:
1. Containment steps
2. Investigation steps
3. Eradication steps
4. Recovery steps

Be specific and actionable. Include commands where appropriate."""
        
        return prompt
    
    def _fallback_narrative(self, incident: IncidentSchema, context: Dict) -> str:
        """Fallback narrative when LLM is unavailable"""
        threat_descriptions = {
            "brute_force": f"Detected brute force attack from {incident.source_ip}. The source IP made {context['event_count']} authentication attempts over {context['time_span']:.0f} seconds, with multiple failed login attempts across {', '.join(context['layers_involved'])} layers.",
            
            "c2_beacon": f"Detected C2 beacon communication from {incident.source_ip}. The source IP made {context['event_count']} outbound connections with near-perfect periodic intervals (avg {context['events_summary'][0]['key_features'].get('interval_mean', 30):.0f}s), consistent with automated beacon behavior.",
            
            "lateral_movement": f"Detected lateral movement from {incident.source_ip}. The source IP attempted connections to {context['events_summary'][0]['key_features'].get('multiple_destinations', 'multiple')} internal hosts using SMB/RDP protocols, indicating potential network traversal.",
            
            "data_exfiltration": f"Detected data exfiltration from {incident.source_ip}. Large volume data transfer ({context['events_summary'][0]['key_features'].get('large_data_transfer', 0) / 1000000:.1f} MB) to external destination, preceded by sensitive file access."
        }
        
        base_narrative = threat_descriptions.get(
            incident.threat_category.value,
            f"Detected suspicious activity from {incident.source_ip}."
        )
        
        confidence_note = f" Confidence: {incident.confidence:.0%}."
        
        mitre_note = f" MITRE ATT&CK: {', '.join([t['id'] for t in incident.mitre_attack])}." if incident.mitre_attack else ""
        
        cross_layer_note = ""
        if len(context['layers_involved']) > 1:
            cross_layer_note = f" This incident spans multiple layers ({', '.join(context['layers_involved'])}), significantly increasing confidence."
        
        return base_narrative + confidence_note + mitre_note + cross_layer_note
    
    def _fallback_remediation(self, incident: IncidentSchema) -> str:
        """Fallback remediation when LLM is unavailable"""
        remediation_templates = {
            "brute_force": """1. IMMEDIATE: Block source IP {ip} at firewall
2. Review all authentication logs for successful logins from this IP
3. Force password reset for any affected accounts
4. Enable account lockout policies if not already configured
5. Implement rate limiting on authentication endpoints
6. Monitor for similar patterns from other IPs""",
            
            "c2_beacon": """1. IMMEDIATE: Isolate infected host {ip} from network
2. Block outbound connections to identified C2 server at firewall
3. Capture memory dump and disk image for forensic analysis
4. Scan host for malware and persistence mechanisms
5. Review process execution logs for initial infection vector
6. Check other hosts for similar beacon patterns""",
            
            "lateral_movement": """1. IMMEDIATE: Disable compromised account credentials
2. Isolate source host {ip} from network
3. Review all accessed systems for signs of compromise
4. Reset credentials for all accounts used in lateral movement
5. Enable SMB signing and disable SMBv1
6. Implement network segmentation to limit lateral movement""",
            
            "data_exfiltration": """1. IMMEDIATE: Block outbound connection to destination IP
2. Isolate source host {ip} from network
3. Identify and secure exfiltrated data (contact legal/compliance)
4. Review file access logs to determine scope of data accessed
5. Investigate how attacker gained access to sensitive data
6. Implement DLP policies to prevent future exfiltration"""
        }
        
        template = remediation_templates.get(
            incident.threat_category.value,
            """1. IMMEDIATE: Isolate affected host {ip}
2. Collect logs and evidence for investigation
3. Perform malware scan and integrity check
4. Review recent user and system activity
5. Implement additional monitoring
6. Document incident for post-mortem analysis"""
        )
        
        return template.format(ip=incident.source_ip)
