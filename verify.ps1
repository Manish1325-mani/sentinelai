Write-Host "========================================" -ForegroundColor Cyan
Write-Host "SentinelAI Project Verification" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$ErrorCount = 0

Write-Host "Checking project structure..." -ForegroundColor Yellow
Write-Host ""

# Backend files
$backendFiles = @(
    "backend\main.py",
    "backend\config.py",
    "backend\database.py",
    "backend\schemas.py",
    "backend\log_generator.py",
    "backend\ml_detector.py",
    "backend\correlation_engine.py",
    "backend\llm_explainer.py",
    "backend\redis_queue.py",
    "backend\pipeline.py",
    "backend\requirements.txt",
    "backend\Dockerfile"
)

foreach ($file in $backendFiles) {
    if (Test-Path $file) {
        Write-Host "[OK] $file" -ForegroundColor Green
    } else {
        Write-Host "[MISSING] $file" -ForegroundColor Red
        $ErrorCount++
    }
}

Write-Host ""
Write-Host "Checking frontend files..." -ForegroundColor Yellow
Write-Host ""

$frontendFiles = @(
    "frontend\package.json",
    "frontend\src\App.js",
    "frontend\src\App.css",
    "frontend\src\index.js",
    "frontend\src\components\Dashboard.js",
    "frontend\src\components\StatsPanel.js",
    "frontend\src\components\IncidentList.js",
    "frontend\src\components\IncidentDetail.js",
    "frontend\src\components\SimulationPanel.js",
    "frontend\public\index.html",
    "frontend\Dockerfile"
)

foreach ($file in $frontendFiles) {
    if (Test-Path $file) {
        Write-Host "[OK] $file" -ForegroundColor Green
    } else {
        Write-Host "[MISSING] $file" -ForegroundColor Red
        $ErrorCount++
    }
}

Write-Host ""
Write-Host "Checking configuration files..." -ForegroundColor Yellow
Write-Host ""

$configFiles = @(
    "docker-compose.yml",
    ".gitignore",
    "README.md",
    "SETUP.md",
    "ARCHITECTURE.md",
    "PROJECT_SUMMARY.md"
)

foreach ($file in $configFiles) {
    if (Test-Path $file) {
        Write-Host "[OK] $file" -ForegroundColor Green
    } else {
        Write-Host "[MISSING] $file" -ForegroundColor Red
        $ErrorCount++
    }
}

Write-Host ""
Write-Host "Checking directories..." -ForegroundColor Yellow
Write-Host ""

$directories = @("backend", "frontend", "ml_models", "data", "logs")

foreach ($dir in $directories) {
    if (Test-Path $dir -PathType Container) {
        Write-Host "[OK] $dir\" -ForegroundColor Green
    } else {
        Write-Host "[MISSING] $dir\" -ForegroundColor Red
        $ErrorCount++
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan

if ($ErrorCount -eq 0) {
    Write-Host "[SUCCESS] All files present!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. Copy backend\.env.example to backend\.env"
    Write-Host "2. Add your ANTHROPIC_API_KEY to backend\.env"
    Write-Host "3. Run: .\start.ps1"
    Write-Host "4. Access: http://localhost:3000"
} else {
    Write-Host "[ERROR] $ErrorCount file(s) missing!" -ForegroundColor Red
    Write-Host "Please check the output above." -ForegroundColor Red
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to continue..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
