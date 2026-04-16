@echo off
echo ========================================
echo SentinelAI Quick Start Script
echo ========================================
echo.

REM Check if Docker is running
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker is not running!
    echo Please start Docker Desktop and try again.
    pause
    exit /b 1
)

echo [1/5] Checking environment file...
if not exist "backend\.env" (
    echo Creating .env file from template...
    copy "backend\.env.example" "backend\.env"
    echo.
    echo IMPORTANT: Please edit backend\.env and add your ANTHROPIC_API_KEY
    echo Press any key after you've added your API key...
    pause
)

echo.
echo [2/5] Stopping any existing containers...
docker-compose down

echo.
echo [3/5] Building Docker images...
docker-compose build

echo.
echo [4/5] Starting services...
docker-compose up -d

echo.
echo [5/5] Waiting for services to be ready...
timeout /t 10 /nobreak >nul

echo.
echo ========================================
echo SentinelAI is now running!
echo ========================================
echo.
echo Frontend:  http://localhost:3000
echo Backend:   http://localhost:8000
echo API Docs:  http://localhost:8000/docs
echo.
echo To view logs: docker-compose logs -f
echo To stop:      docker-compose down
echo.
echo Press any key to open the application in your browser...
pause >nul

start http://localhost:3000

echo.
echo Showing logs (Press Ctrl+C to exit)...
docker-compose logs -f
