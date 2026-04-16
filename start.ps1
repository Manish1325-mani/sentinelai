Write-Host "========================================" -ForegroundColor Cyan
Write-Host "SentinelAI Quick Start Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Docker is running
try {
    docker info 2>&1 | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "Docker not running"
    }
} catch {
    Write-Host "ERROR: Docker is not running!" -ForegroundColor Red
    Write-Host "Please start Docker Desktop and try again." -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "[1/5] Checking environment file..." -ForegroundColor Yellow
if (-not (Test-Path "backend\.env")) {
    Write-Host "Creating .env file from template..." -ForegroundColor Yellow
    Copy-Item "backend\.env.example" "backend\.env"
    Write-Host ""
    Write-Host "IMPORTANT: Please edit backend\.env and add your ANTHROPIC_API_KEY" -ForegroundColor Red
    Write-Host "Press Enter after you've added your API key..." -ForegroundColor Yellow
    Read-Host
}

Write-Host ""
Write-Host "[2/5] Stopping any existing containers..." -ForegroundColor Yellow
docker-compose down 2>&1 | Out-Null

Write-Host ""
Write-Host "[3/5] Building Docker images..." -ForegroundColor Yellow
docker-compose build

Write-Host ""
Write-Host "[4/5] Starting services..." -ForegroundColor Yellow
docker-compose up -d

Write-Host ""
Write-Host "[5/5] Waiting for services to be ready..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "SentinelAI is now running!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Frontend:  http://localhost:3000" -ForegroundColor Cyan
Write-Host "Backend:   http://localhost:8000" -ForegroundColor Cyan
Write-Host "API Docs:  http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "To view logs: docker-compose logs -f" -ForegroundColor Yellow
Write-Host "To stop:      docker-compose down" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press Enter to open the application in your browser..." -ForegroundColor Yellow
Read-Host

Start-Process "http://localhost:3000"

Write-Host ""
Write-Host "Showing logs (Press Ctrl+C to exit)..." -ForegroundColor Yellow
docker-compose logs -f
