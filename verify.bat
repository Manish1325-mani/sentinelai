@echo off
echo ========================================
echo SentinelAI Project Verification
echo ========================================
echo.

set ERROR=0

echo Checking project structure...
echo.

REM Backend files
if exist "backend\main.py" (echo [OK] backend\main.py) else (echo [MISSING] backend\main.py & set ERROR=1)
if exist "backend\config.py" (echo [OK] backend\config.py) else (echo [MISSING] backend\config.py & set ERROR=1)
if exist "backend\database.py" (echo [OK] backend\database.py) else (echo [MISSING] backend\database.py & set ERROR=1)
if exist "backend\schemas.py" (echo [OK] backend\schemas.py) else (echo [MISSING] backend\schemas.py & set ERROR=1)
if exist "backend\log_generator.py" (echo [OK] backend\log_generator.py) else (echo [MISSING] backend\log_generator.py & set ERROR=1)
if exist "backend\ml_detector.py" (echo [OK] backend\ml_detector.py) else (echo [MISSING] backend\ml_detector.py & set ERROR=1)
if exist "backend\correlation_engine.py" (echo [OK] backend\correlation_engine.py) else (echo [MISSING] backend\correlation_engine.py & set ERROR=1)
if exist "backend\llm_explainer.py" (echo [OK] backend\llm_explainer.py) else (echo [MISSING] backend\llm_explainer.py & set ERROR=1)
if exist "backend\redis_queue.py" (echo [OK] backend\redis_queue.py) else (echo [MISSING] backend\redis_queue.py & set ERROR=1)
if exist "backend\pipeline.py" (echo [OK] backend\pipeline.py) else (echo [MISSING] backend\pipeline.py & set ERROR=1)
if exist "backend\requirements.txt" (echo [OK] backend\requirements.txt) else (echo [MISSING] backend\requirements.txt & set ERROR=1)
if exist "backend\Dockerfile" (echo [OK] backend\Dockerfile) else (echo [MISSING] backend\Dockerfile & set ERROR=1)

echo.
echo Checking frontend files...
echo.

if exist "frontend\package.json" (echo [OK] frontend\package.json) else (echo [MISSING] frontend\package.json & set ERROR=1)
if exist "frontend\src\App.js" (echo [OK] frontend\src\App.js) else (echo [MISSING] frontend\src\App.js & set ERROR=1)
if exist "frontend\src\App.css" (echo [OK] frontend\src\App.css) else (echo [MISSING] frontend\src\App.css & set ERROR=1)
if exist "frontend\src\index.js" (echo [OK] frontend\src\index.js) else (echo [MISSING] frontend\src\index.js & set ERROR=1)
if exist "frontend\src\components\Dashboard.js" (echo [OK] frontend\src\components\Dashboard.js) else (echo [MISSING] frontend\src\components\Dashboard.js & set ERROR=1)
if exist "frontend\src\components\StatsPanel.js" (echo [OK] frontend\src\components\StatsPanel.js) else (echo [MISSING] frontend\src\components\StatsPanel.js & set ERROR=1)
if exist "frontend\src\components\IncidentList.js" (echo [OK] frontend\src\components\IncidentList.js) else (echo [MISSING] frontend\src\components\IncidentList.js & set ERROR=1)
if exist "frontend\src\components\IncidentDetail.js" (echo [OK] frontend\src\components\IncidentDetail.js) else (echo [MISSING] frontend\src\components\IncidentDetail.js & set ERROR=1)
if exist "frontend\src\components\SimulationPanel.js" (echo [OK] frontend\src\components\SimulationPanel.js) else (echo [MISSING] frontend\src\components\SimulationPanel.js & set ERROR=1)
if exist "frontend\public\index.html" (echo [OK] frontend\public\index.html) else (echo [MISSING] frontend\public\index.html & set ERROR=1)
if exist "frontend\Dockerfile" (echo [OK] frontend\Dockerfile) else (echo [MISSING] frontend\Dockerfile & set ERROR=1)

echo.
echo Checking configuration files...
echo.

if exist "docker-compose.yml" (echo [OK] docker-compose.yml) else (echo [MISSING] docker-compose.yml & set ERROR=1)
if exist ".gitignore" (echo [OK] .gitignore) else (echo [MISSING] .gitignore & set ERROR=1)
if exist "README.md" (echo [OK] README.md) else (echo [MISSING] README.md & set ERROR=1)
if exist "SETUP.md" (echo [OK] SETUP.md) else (echo [MISSING] SETUP.md & set ERROR=1)
if exist "ARCHITECTURE.md" (echo [OK] ARCHITECTURE.md) else (echo [MISSING] ARCHITECTURE.md & set ERROR=1)
if exist "PROJECT_SUMMARY.md" (echo [OK] PROJECT_SUMMARY.md) else (echo [MISSING] PROJECT_SUMMARY.md & set ERROR=1)
if exist "start.bat" (echo [OK] start.bat) else (echo [MISSING] start.bat & set ERROR=1)

echo.
echo Checking directories...
echo.

if exist "backend\" (echo [OK] backend\) else (echo [MISSING] backend\ & set ERROR=1)
if exist "frontend\" (echo [OK] frontend\) else (echo [MISSING] frontend\ & set ERROR=1)
if exist "ml_models\" (echo [OK] ml_models\) else (echo [MISSING] ml_models\ & set ERROR=1)
if exist "data\" (echo [OK] data\) else (echo [MISSING] data\ & set ERROR=1)
if exist "logs\" (echo [OK] logs\) else (echo [MISSING] logs\ & set ERROR=1)

echo.
echo ========================================

if %ERROR%==0 (
    echo [SUCCESS] All files present!
    echo.
    echo Next steps:
    echo 1. Copy backend\.env.example to backend\.env
    echo 2. Add your ANTHROPIC_API_KEY to backend\.env
    echo 3. Run: docker-compose up -d
    echo 4. Access: http://localhost:3000
) else (
    echo [ERROR] Some files are missing!
    echo Please check the output above.
)

echo ========================================
pause
