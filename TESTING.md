# SentinelAI Testing Guide

## Quick Verification

Run the verification script to check all files are present:
```bash
verify.bat
```

## Manual Testing Workflow

### 1. Environment Setup Test

**Objective:** Verify all services start correctly

**Steps:**
1. Run `docker-compose up -d`
2. Check all containers are running:
   ```bash
   docker-compose ps
   ```
3. Expected output: 4 services running (postgres, redis, backend, frontend)

**Success Criteria:**
- All containers show "Up" status
- No error messages in logs

### 2. Backend API Test

**Objective:** Verify backend is responding

**Steps:**
1. Open browser to http://localhost:8000
2. Should see JSON response:
   ```json
   {
     "status": "online",
     "service": "SentinelAI",
     "version": "1.0.0"
   }
   ```
3. Open http://localhost:8000/docs
4. Should see interactive API documentation

**Success Criteria:**
- Health check returns 200 OK
- API docs page loads
- All endpoints visible in docs

### 3. Frontend Test

**Objective:** Verify frontend loads and connects

**Steps:**
1. Open browser to http://localhost:3000
2. Should see SentinelAI dashboard
3. Check connection status indicator (top right)
4. Should show "Live" with green indicator

**Success Criteria:**
- Dashboard loads without errors
- WebSocket connects (green indicator)
- All panels visible (Stats, Timeline, Incidents, Simulation)

### 4. ML Model Training Test

**Objective:** Verify ML models can be trained

**Steps:**
1. In dashboard, click "Train Models" button
2. Wait for completion (10-15 seconds)
3. Check browser console for errors
4. Should see success alert

**Success Criteria:**
- Training completes without errors
- Success message displayed
- No errors in backend logs

**Verify:**
```bash
docker-compose logs backend | grep "Training"
```

### 5. Attack Simulation Test

**Objective:** Verify end-to-end threat detection

**Test 5.1: Brute Force Attack**
1. Click "Brute Force Attack" in simulation panel
2. Wait 5-10 seconds
3. Observe incidents appearing in real-time
4. Check stats panel updates
5. Click on an incident to view details

**Expected Results:**
- Multiple incidents appear
- Severity: Medium to High
- Threat category: brute_force
- MITRE: T1110
- Narrative mentions "failed authentication attempts"

**Test 5.2: C2 Beacon**
1. Click "C2 Beacon" in simulation panel
2. Wait 5-10 seconds
3. Observe incidents

**Expected Results:**
- Incidents appear
- Severity: High to Critical
- Threat category: c2_beacon
- MITRE: T1071.001, T1573
- Narrative mentions "periodic connections" or "beacon behavior"

**Test 5.3: Lateral Movement**
1. Click "Lateral Movement" in simulation panel
2. Wait 5-10 seconds
3. Observe incidents

**Expected Results:**
- Incidents appear
- Severity: Medium to High
- Threat category: lateral_movement
- MITRE: T1021.002, T1021.001
- Narrative mentions "SMB" or "RDP" or "network traversal"

**Test 5.4: Data Exfiltration**
1. Click "Data Exfiltration" in simulation panel
2. Wait 5-10 seconds
3. Observe incidents

**Expected Results:**
- Incidents appear
- Severity: High to Critical
- Threat category: data_exfiltration
- MITRE: T1041, T1048
- Narrative mentions "large data transfer" or "exfiltration"

### 6. Cross-Layer Correlation Test

**Objective:** Verify confidence escalation works

**Steps:**
1. Run "Mixed Traffic" simulation
2. Observe incidents with multiple layers
3. Compare confidence scores

**Expected Results:**
- Single-layer incidents: Lower confidence, Medium severity
- Multi-layer incidents: Higher confidence, High/Critical severity
- Layers_involved field shows multiple layers

**Verify Correlation:**
- Check incident detail
- Should see "Layers Involved" with 2+ layers
- Confidence should be >70%

### 7. LLM Narrative Test

**Objective:** Verify LLM generates narratives

**Prerequisites:**
- ANTHROPIC_API_KEY must be set in backend/.env

**Steps:**
1. Run any simulation
2. Click on incident
3. Check "Narrative" section
4. Check "Remediation Steps" section

**Expected Results:**
- Narrative is detailed (not template)
- Mentions specific indicators
- Includes confidence level
- Remediation has numbered steps
- Steps are specific to threat type

**Fallback Test:**
1. Remove ANTHROPIC_API_KEY from .env
2. Restart backend: `docker-compose restart backend`
3. Run simulation
4. Check incident narrative

**Expected Results:**
- Template-based narrative appears
- Still provides useful information
- No errors in logs

### 8. Real-Time Updates Test

**Objective:** Verify WebSocket live updates

**Steps:**
1. Open dashboard in browser
2. Open browser developer console (F12)
3. Go to Network tab, filter by WS
4. Run a simulation
5. Watch WebSocket messages

**Expected Results:**
- WebSocket connection established
- Messages appear as incidents are created
- Dashboard updates without refresh
- Stats panel updates automatically

### 9. Timeline Visualization Test

**Objective:** Verify timeline chart updates

**Steps:**
1. Note current timeline (should be empty initially)
2. Run multiple simulations
3. Observe timeline chart updating
4. Check different severity colors

**Expected Results:**
- Chart shows stacked areas
- Colors match severity (red=critical, orange=high, etc.)
- Hover shows tooltip with counts
- X-axis shows time periods

### 10. Filtering Test

**Objective:** Verify incident filtering works

**Steps:**
1. Run "Mixed Traffic" simulation multiple times
2. Click "All" filter - should show all incidents
3. Click "Critical" filter - should show only critical
4. Click "High" filter - should show only high

**Expected Results:**
- Filters work correctly
- Incident count updates
- Only matching incidents shown

### 11. Database Persistence Test

**Objective:** Verify data persists across restarts

**Steps:**
1. Run simulations to create incidents
2. Note incident count
3. Restart backend: `docker-compose restart backend`
4. Refresh dashboard
5. Check incident count

**Expected Results:**
- Incidents still present after restart
- Count matches pre-restart
- No data loss

### 12. Performance Test

**Objective:** Verify system handles load

**Steps:**
1. Run "Mixed Traffic" simulation 5 times rapidly
2. Monitor system resources
3. Check for errors in logs
4. Verify all incidents processed

**Expected Results:**
- System remains responsive
- All events processed
- No errors in logs
- Queue lengths return to 0

**Check Queue:**
```bash
docker-compose exec redis redis-cli
> XLEN sentinelai:raw_events
> XLEN sentinelai:normalized_events
> XLEN sentinelai:detected_events
```

### 13. API Endpoint Tests

**Test via curl or Postman:**

**Get Stats:**
```bash
curl http://localhost:8000/api/stats
```

**Get Incidents:**
```bash
curl http://localhost:8000/api/incidents?limit=10
```

**Get Timeline:**
```bash
curl http://localhost:8000/api/timeline?hours=24
```

**Simulate Attack:**
```bash
curl -X POST http://localhost:8000/api/simulate/brute_force
```

**Train Models:**
```bash
curl -X POST http://localhost:8000/api/train
```

**Expected Results:**
- All endpoints return 200 OK
- JSON responses are valid
- Data matches dashboard

### 14. Error Handling Test

**Test 14.1: Invalid Simulation**
```bash
curl -X POST http://localhost:8000/api/simulate/invalid_scenario
```
**Expected:** 400 Bad Request with error message

**Test 14.2: Invalid Incident ID**
```bash
curl http://localhost:8000/api/incidents/99999
```
**Expected:** 404 Not Found

**Test 14.3: Database Connection Loss**
1. Stop postgres: `docker-compose stop postgres`
2. Try to access incidents
3. Restart postgres: `docker-compose start postgres`

**Expected:** Graceful error handling, recovery after restart

### 15. Clear Data Test

**Objective:** Verify data clearing works

**Steps:**
1. Create some incidents
2. Click "Clear All Data" button
3. Confirm dialog
4. Check dashboard

**Expected Results:**
- All incidents removed
- Stats show 0 incidents
- Timeline chart empty
- Success message displayed

## Automated Testing

### Backend Unit Tests (Future)

Create `backend/test_detector.py`:
```python
import pytest
from ml_detector import ThreatDetector
from schemas import NormalizedEvent, LayerType
from datetime import datetime

def test_detector_initialization():
    detector = ThreatDetector()
    assert detector is not None
    assert not detector.is_trained

def test_feature_extraction():
    detector = ThreatDetector()
    event = NormalizedEvent(
        timestamp=datetime.utcnow(),
        layer=LayerType.NETWORK,
        source_ip="192.168.1.100",
        dest_ip="8.8.8.8",
        user=None,
        action="connection",
        raw_data={"bytes_sent": 1000}
    )
    features = detector.extract_features(event)
    assert "hour" in features
    assert "is_internal_src" in features
    assert features["bytes_sent"] == 1000.0
```

Run tests:
```bash
cd backend
pytest test_detector.py -v
```

## Troubleshooting Common Issues

### Issue: WebSocket won't connect
**Solution:**
1. Check backend is running: `docker-compose ps`
2. Check backend logs: `docker-compose logs backend`
3. Verify port 8000 is not blocked
4. Try different browser

### Issue: No incidents appearing
**Solution:**
1. Train models first
2. Check Redis is running: `docker-compose ps redis`
3. Check backend logs for errors
4. Verify pipeline workers started

### Issue: LLM narratives are generic
**Solution:**
1. Verify ANTHROPIC_API_KEY is set
2. Check API key is valid
3. Check backend logs for API errors
4. System uses fallback templates if API fails (this is normal)

### Issue: High memory usage
**Solution:**
1. Reduce batch sizes in config.py
2. Clear old data periodically
3. Implement data retention policy
4. Use TimescaleDB compression

### Issue: Slow performance
**Solution:**
1. Check database indexes exist
2. Reduce correlation window
3. Increase worker count
4. Use Redis persistence settings

## Success Checklist

- [ ] All services start successfully
- [ ] Backend API responds
- [ ] Frontend loads and connects
- [ ] ML models train successfully
- [ ] All 5 attack simulations work
- [ ] Incidents appear in real-time
- [ ] Cross-layer correlation works
- [ ] LLM narratives generate
- [ ] Timeline chart updates
- [ ] Filtering works correctly
- [ ] Data persists across restarts
- [ ] API endpoints respond correctly
- [ ] Error handling works
- [ ] Clear data works

## Performance Benchmarks

**Expected Performance:**
- Event ingestion: 500+ events/second
- Detection latency: <100ms per event
- Correlation latency: <200ms
- LLM generation: 1-3 seconds
- End-to-end: 1.5-3.5 seconds
- Dashboard update: <100ms

**Measure Performance:**
```bash
# Check event processing rate
docker-compose logs backend | grep "events/sec"

# Check queue depths
docker-compose exec redis redis-cli XLEN sentinelai:raw_events
```

## Conclusion

If all tests pass, SentinelAI is working correctly and ready for demonstration or deployment!
