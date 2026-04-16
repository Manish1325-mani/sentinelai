Write-Host "========================================" -ForegroundColor Cyan
Write-Host "SentinelAI API Test Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Test 1: Check if backend is online
Write-Host "[1/4] Testing backend health..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000" -Method Get
    Write-Host "✅ Backend is online!" -ForegroundColor Green
    Write-Host "   Status: $($response.status)" -ForegroundColor Gray
    Write-Host "   Service: $($response.service)" -ForegroundColor Gray
    Write-Host "   Version: $($response.version)" -ForegroundColor Gray
} catch {
    Write-Host "❌ Backend is not responding!" -ForegroundColor Red
    Write-Host "   Error: $_" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Test 2: Train models
Write-Host "[2/4] Training ML models..." -ForegroundColor Yellow
Write-Host "   (This will take 15-20 seconds...)" -ForegroundColor Gray
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/train" -Method Post
    Write-Host "✅ Models trained successfully!" -ForegroundColor Green
    Write-Host "   Message: $($response.message)" -ForegroundColor Gray
    Write-Host "   Training samples: $($response.training_samples)" -ForegroundColor Gray
} catch {
    Write-Host "❌ Training failed!" -ForegroundColor Red
    Write-Host "   Error: $_" -ForegroundColor Red
}

Write-Host ""

# Test 3: Simulate C2 Beacon attack
Write-Host "[3/4] Simulating C2 Beacon attack..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/simulate/c2_beacon" -Method Post
    Write-Host "✅ Attack simulation started!" -ForegroundColor Green
    Write-Host "   Scenario: $($response.scenario)" -ForegroundColor Gray
    Write-Host "   Events generated: $($response.events_generated)" -ForegroundColor Gray
    Write-Host "   Message: $($response.message)" -ForegroundColor Gray
} catch {
    Write-Host "❌ Simulation failed!" -ForegroundColor Red
    Write-Host "   Error: $_" -ForegroundColor Red
}

Write-Host ""

# Wait for processing
Write-Host "   Waiting 5 seconds for events to process..." -ForegroundColor Gray
Start-Sleep -Seconds 5

Write-Host ""

# Test 4: Check for incidents
Write-Host "[4/4] Checking for detected incidents..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/incidents?limit=10" -Method Get
    $incidentCount = $response.Count
    
    if ($incidentCount -gt 0) {
        Write-Host "✅ Found $incidentCount incident(s)!" -ForegroundColor Green
        Write-Host ""
        Write-Host "   Latest Incidents:" -ForegroundColor Cyan
        
        foreach ($incident in $response | Select-Object -First 3) {
            Write-Host "   ---" -ForegroundColor Gray
            Write-Host "   Threat: $($incident.threat_category)" -ForegroundColor Yellow
            Write-Host "   Severity: $($incident.severity)" -ForegroundColor $(
                if ($incident.severity -eq "Critical") { "Red" }
                elseif ($incident.severity -eq "High") { "DarkYellow" }
                elseif ($incident.severity -eq "Medium") { "Yellow" }
                else { "Green" }
            )
            Write-Host "   Source IP: $($incident.source_ip)" -ForegroundColor Gray
            Write-Host "   Confidence: $([math]::Round($incident.confidence * 100, 1))%" -ForegroundColor Gray
            Write-Host "   Layers: $($incident.layers_involved -join ', ')" -ForegroundColor Gray
        }
    } else {
        Write-Host "⚠️  No incidents detected yet" -ForegroundColor Yellow
        Write-Host "   Try running the simulation again or wait a few more seconds" -ForegroundColor Gray
    }
} catch {
    Write-Host "❌ Failed to retrieve incidents!" -ForegroundColor Red
    Write-Host "   Error: $_" -ForegroundColor Red
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "✅ Testing Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Open dashboard: http://localhost:3000" -ForegroundColor Cyan
Write-Host "2. View incidents in the dashboard" -ForegroundColor Cyan
Write-Host "3. Click on an incident to see AI explanation" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
