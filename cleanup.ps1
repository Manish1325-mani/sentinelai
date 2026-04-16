# SentinelAI - Cleanup Script
# Removes redundant and duplicate documentation files

Write-Host "=== SentinelAI Cleanup Script ===" -ForegroundColor Cyan
Write-Host ""

$filesToRemove = @(
    "PROJECT_COMPLETE.md",
    "GET_STARTED.md",
    "DEMO_GUIDE.md",
    "DIRECTORY_GUIDE.md",
    "SIMPLE_GUIDE.md",
    "LIVE_TIMELINE.md",
    "THEME_UPDATE.md",
    "start.bat",
    "verify.bat"
)

Write-Host "Files to be removed (redundant documentation):" -ForegroundColor Yellow
foreach ($file in $filesToRemove) {
    if (Test-Path $file) {
        Write-Host "  - $file" -ForegroundColor White
    }
}

Write-Host ""
$confirm = Read-Host "Do you want to remove these files? (Y/N)"

if ($confirm -eq "Y" -or $confirm -eq "y") {
    Write-Host ""
    Write-Host "Removing files..." -ForegroundColor Green
    
    foreach ($file in $filesToRemove) {
        if (Test-Path $file) {
            Remove-Item $file -Force
            Write-Host "  Removed: $file" -ForegroundColor Green
        }
    }
    
    Write-Host ""
    Write-Host "Cleanup complete!" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Kept essential files:" -ForegroundColor Green
    Write-Host "  - README.md (main documentation)" -ForegroundColor White
    Write-Host "  - ARCHITECTURE.md (technical details)" -ForegroundColor White
    Write-Host "  - PROJECT_SUMMARY.md (overview)" -ForegroundColor White
    Write-Host "  - HOW_TO_RUN.md (setup guide)" -ForegroundColor White
    Write-Host "  - SETUP.md (installation)" -ForegroundColor White
    Write-Host "  - TESTING.md (testing guide)" -ForegroundColor White
    Write-Host "  - LINKEDIN_POST.md (social media)" -ForegroundColor White
    Write-Host "  - run-project.ps1 (main startup script)" -ForegroundColor White
    Write-Host "  - start.ps1 (alternative startup)" -ForegroundColor White
    Write-Host "  - verify.ps1 (verification script)" -ForegroundColor White
    Write-Host "  - test-api.ps1 (API testing)" -ForegroundColor White
    Write-Host "  - test-full.ps1 (full testing)" -ForegroundColor White
    Write-Host "  - push-to-github.ps1 (git helper)" -ForegroundColor White
} else {
    Write-Host ""
    Write-Host "Cleanup cancelled." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Note: All essential project files remain intact." -ForegroundColor Gray
