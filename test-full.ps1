Write-Host "========================================" -ForegroundColor Cyan
Write-Host "SentinelAI End-to-End Test" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$ErrorCount = 0

# Test 1: Check services
Write-Host "[1/8] Checking services..." -ForegroundColor Yellow
$services = docker-compose ps --format json | ConvertFrom-Json
$requiredServices = @("sentinelai-postgres", "sentinelai-redis", "sentinelai-backend", "sentinelai-frontend")

foreach ($svc in $requiredServices) {
    $found = $services | Where-Object { $_.Name -eq $svc -and $_.State -eq "running" }
    if ($found) {
        Write-Host "  ✅ $svc is running" -ForegroundColor Green
    } else {
        Write-Host "  ❌ $svc is NOT running" -ForegroundColor Red
        $ErrorCount++
    }
}

if ($ErrorCount -gt 0) {
    Write-Host ""
    Write-Host "❌ Some services are not running. Please run: docker-compose up -d" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Test 2: Check backend health
Write-Host "[2/8] Testing backend health..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000" -Method Get -TimeoutSec 5
    Write-Host "  ✅ Backend is online" -ForegroundColor Green
    Write-Host "     Status: $($response.status)" -ForegroundColor Gray
} catch {
    Write-Host "  ❌ Backend is not responding" -ForegroundColor Red
    Write-Host "     Error: $_" -ForegroundColor Red
    $ErrorCount++
}

Write-Host ""

# Test 3: Clear old data
Write-Host "[3/8] Clearing old data..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/clear" -Method Post
    Write-Host "  ✅ Data cleared" -ForegroundColor Green
} catch {
    Write-Host "  ⚠️  Could not clear data (may be empty)" -ForegroundColor Yellow
}

Write-Host ""

# Test 4: Train models
Write-Host "[4/8] Training ML models..." -ForegroundColor Yellow
Write-Host "     (This takes 15-20 seconds...)" -ForegroundColor Gray
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/train" -Method Post -TimeoutSec 30
    Write-Host "  ✅ Models trained successfully" -ForegroundColor Green
    Write-Host "     Training samples: $($response.training_samples)" -ForegroundColor Gray
} catch {
    Write-Host "  ❌ Training failed" -ForegroundColor Red
    Write-Host "     Error: $_" -ForegroundColor Red
    $ErrorCount++
}

Write-Host ""

# Test 5: Simulate attack
Write-Host "[5/8] Simulating C2 Beacon attack..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/simulate/c2_beacon" -Method Post -TimeoutSec 10
    Write-Host "  ✅ Attack simulation started" -ForegroundColor Green
    Write-Host "     Scenario: $($response.scenario)" -ForegroundColor Gray
    Write-Host "     Events generated: $($response.events_generated)" -ForegroundColor Gray
} catch {
    Write-Host "  ❌ Simulation failed" -ForegroundColor Red
    Write-Host "     Error: $_" -ForegroundColor Red
    $ErrorCount++
}

Write-Host ""

# Test 6: Wait for processing
Write-Host "[6/8] Waiting for event processing..." -ForegroundColor Yellow
Write-Host "     (Waiting 10 seconds for pipeline to process events...)" -ForegroundColor Gray
Start-Sleep -Seconds 10

# Test 7: Check queue lengths
Write-Host ""
Write-Host "[7/8] Checking event queues..." -ForegroundColor Yellow
try {
    $stats = Invoke-RestMethod -Uri "http://localhost:8000/api/stats" -Method Get
    Write-Host "  Queue lengths:" -ForegroundColor Gray
    Write-Host "     Raw events: $($stats.queue.raw)" -ForegroundColor Gray
    Write-Host "     Normalized events: $($stats.queue.normalized)" -ForegroundColor Gray
    Write-Host "     Detected events: $($stats.queue.detected)" -ForegroundColor Gray
    Write-Host "  Events processed:" -ForegroundColor Gray
    Write-Host "     Total: $($stats.events.total)" -ForegroundColor Gray
    Write-Host "     Anomalous: $($stats.events.anomalous)" -ForegroundColor Gray
} catch {
    Write-Host "  ⚠️  Could not get queue stats" -ForegroundColor Yellow
}

Write-Host ""

# Test 8: Check for incidents
Write-Host "[8/8] Checking for detected incidents..." -ForegroundColor Yellow
try {
    $incidents = Invoke-RestMethod -Uri "http://localhost:8000/api/incidents?limit=10" -Method Get
    $incidentCount = $incidents.Count
    
    if ($incidentCount -gt 0) {
        Write-Host "  ✅ SUCCESS! Found $incidentCount incident(s)!" -ForegroundColor Green
        Write-Host ""
        Write-Host "  Latest Incidents:" -ForegroundColor Cyan
        
        foreach ($incident in $incidents | Select-Object -First 5) {
            Write-Host "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
            Write-Host "  🎯 Threat: $($incident.threat_category.ToUpper())" -ForegroundColor Yellow
            Write-Host "  📊 Severity: $($incident.severity)" -ForegroundColor $(
                if ($incident.severity -eq "Critical") { "Red" }
                elseif ($incident.severity -eq "High") { "DarkYellow" }
                elseif ($incident.severity -eq "Medium") { "Yellow" }
                else { "Green" }
            )
            Write-Host "  🌐 Source IP: $($incident.source_ip)" -ForegroundColor Gray
            Write-Host "  🎲 Confidence: $([math]::Round($incident.confidence * 100, 1))%" -ForegroundColor Cyan
            Write-Host "  📡 Layers: $($incident.layers_involved -join ', ')" -ForegroundColor Gray
            
            if ($incident.mitre_attack -and $incident.mitre_attack.Count -gt 0) {
                $mitreIds = $incident.mitre_attack | ForEach-Object { $_.id }
                Write-Host "  🎯 MITRE: $($mitreIds -join ', ')" -ForegroundColor Magenta
            }
            
            if ($incident.narrative) {
                Write-Host "  📝 Narrative:" -ForegroundColor Cyan
                $narrative = $incident.narrative
                if ($narrative.Length -gt 200) {
                    $narrative = $narrative.Substring(0, 200) + "..."
                }
                Write-Host "     $narrative" -ForegroundColor White
            }
        }
        
        Write-Host "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray
        
    } else {
        Write-Host "  ❌ No incidents detected!" -ForegroundColor Red
        Write-Host ""
        Write-Host "  Troubleshooting:" -ForegroundColor Yellow
        Write-Host "  1. Check backend logs: docker-compose logs backend --tail 50" -ForegroundColor Gray
        Write-Host "  2. Check if workers are running" -ForegroundColor Gray
        Write-Host "  3. Try running simulation again" -ForegroundColor Gray
        $ErrorCount++
    }
} catch {
    Write-Host "  ❌ Failed to retrieve incidents" -ForegroundColor Red
    Write-Host "     Error: $_" -ForegroundColor Red
    $ErrorCount++
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan

if ($ErrorCount -eq 0) {
    Write-Host "✅ ALL TESTS PASSED!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "🎉 SentinelAI is working perfectly!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. Open dashboard: http://localhost:3000" -ForegroundColor Cyan
    Write-Host "2. Click on any incident to see full details" -ForegroundColor Cyan
    Write-Host "3. Try other attack simulations" -ForegroundColor Cyan
    Write-Host "4. Present your demo!" -ForegroundColor Cyan
} else {
    Write-Host "❌ $ErrorCount TEST(S) FAILED" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Troubleshooting steps:" -ForegroundColor Yellow
    Write-Host "1. Check backend logs:" -ForegroundColor Cyan
    Write-Host "   docker-compose logs backend --tail 100" -ForegroundColor Gray
    Write-Host ""
    Write-Host "2. Restart services:" -ForegroundColor Cyan
    Write-Host "   docker-compose restart" -ForegroundColor Gray
    Write-Host ""
    Write-Host "3. Check for errors:" -ForegroundColor Cyan
    Write-Host "   docker-compose logs backend | Select-String -Pattern 'error' -CaseSensitive:$false" -ForegroundColor Gray
}

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
