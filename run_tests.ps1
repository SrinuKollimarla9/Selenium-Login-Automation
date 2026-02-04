# ============================================
# Selenium Test Execution Script (Windows)
# ============================================

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  Selenium Login Automation Framework" -ForegroundColor Cyan
Write-Host "  Test Execution Started" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Create reports directory if it doesn't exist
if (-not (Test-Path -Path "reports")) {
    New-Item -ItemType Directory -Path "reports" | Out-Null
}

# Check if virtual environment exists
if (Test-Path -Path "venv") {
    Write-Host "Activating virtual environment..." -ForegroundColor Yellow
    .\venv\Scripts\Activate.ps1
}

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet

Write-Host ""
Write-Host "Running tests..." -ForegroundColor Green
Write-Host ""

# Run pytest with HTML report
pytest tests/ `
    --html=reports/test_report.html `
    --self-contained-html `
    -v `
    --tb=short

# Check exit code
if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host "  ✅ All Tests Passed!" -ForegroundColor Green
    Write-Host "==========================================" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Red
    Write-Host "  ❌ Some Tests Failed" -ForegroundColor Red
    Write-Host "==========================================" -ForegroundColor Red
}

Write-Host ""
Write-Host "📊 Test report generated: reports/test_report.html" -ForegroundColor Cyan
Write-Host ""
