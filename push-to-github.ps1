# SentinelAI - Push to GitHub Script

Write-Host "=== SentinelAI GitHub Push Script ===" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: Git is not installed. Please install Git first." -ForegroundColor Red
    exit 1
}

# Get GitHub repository URL from user
Write-Host "Enter your GitHub repository URL (e.g., https://github.com/username/sentinelai.git):" -ForegroundColor Yellow
$repoUrl = Read-Host

if ([string]::IsNullOrWhiteSpace($repoUrl)) {
    Write-Host "ERROR: Repository URL cannot be empty" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Step 1: Initializing Git repository..." -ForegroundColor Green
git init

Write-Host ""
Write-Host "Step 2: Adding all files..." -ForegroundColor Green
git add .

Write-Host ""
Write-Host "Step 3: Creating initial commit..." -ForegroundColor Green
git commit -m "Initial commit: SentinelAI - Context-Aware Threat Intelligence Engine"

Write-Host ""
Write-Host "Step 4: Setting main branch..." -ForegroundColor Green
git branch -M main

Write-Host ""
Write-Host "Step 5: Adding remote origin..." -ForegroundColor Green
git remote add origin $repoUrl

Write-Host ""
Write-Host "Step 6: Pushing to GitHub..." -ForegroundColor Green
git push -u origin main

Write-Host ""
Write-Host "=== Push Complete! ===" -ForegroundColor Cyan
Write-Host "Your project is now on GitHub: $repoUrl" -ForegroundColor Green
