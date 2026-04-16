# SentinelAI - Complete Project Startup Script

Write-Host "=== SentinelAI - Starting Complete Project ===" -ForegroundColor Cyan
Write-Host ""

# Stop existing containers
Write-Host "Step 1: Stopping existing containers..." -ForegroundColor Green
docker-compose down
Write-Host ""

# Build containers
Write-Host "Step 2: Building Docker containers..." -ForegroundColor Green
docker-compose build
Write-Host ""

# Start containers
Write-Host "Step 3: Starting all services..." -ForegroundColor Green
docker-compose up -d
Write-Host ""

# Wait for services
Write-Host "Step 4: Waiting for services (15 seconds)..." -ForegroundColor Green
Start-Sleep -Seconds 15
Write-Host ""

Write-Host "=== SentinelAI is Running! ===" -ForegroundColor Cyan
Write-Host ""
Write-Host "Dashboard: http://localhost:3000" -ForegroundColor Green
Write-Host "Backend API: http://localhost:8000" -ForegroundColor Green
Write-Host "API Docs: http://localhost:8000/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "1. Open http://localhost:3000" -ForegroundColor White
Write-Host "2. Click Train Models" -ForegroundColor White
Write-Host "3. Click C2 Beacon to simulate attack" -ForegroundColor White
Write-Host "4. Watch incidents appear!" -ForegroundColor White
Write-Host ""

# Open browser
Start-Process "http://localhost:3000"
