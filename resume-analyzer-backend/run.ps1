# Quick run script - uses venv Python directly
# Run: .\run.ps1

Write-Host "Starting Resume Analyzer Backend..." -ForegroundColor Cyan
Write-Host ""

# Check if venv exists
if (-not (Test-Path "venv\Scripts\python.exe")) {
    Write-Host "ERROR: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    .\venv\Scripts\python.exe -m pip install -r requirements.txt
}

# Check if packages are installed
Write-Host "Checking dependencies..." -ForegroundColor Yellow
$check = .\venv\Scripts\python.exe -c "import uvicorn" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    .\venv\Scripts\python.exe -m pip install -r requirements.txt
}

# Start server
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Server starting on http://localhost:8000" -ForegroundColor Green
Write-Host "Press CTRL+C to stop" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000

