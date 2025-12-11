# Script to start the backend server
# Run this: .\START_SERVER.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting Resume Analyzer Backend" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Check if venv exists
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to create virtual environment!" -ForegroundColor Red
        Write-Host "Make sure Python is installed and in your PATH." -ForegroundColor Yellow
        exit 1
    }
    Write-Host "Virtual environment created!" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
} elseif (Test-Path "venv\Scripts\activate.bat") {
    Write-Host "Using batch file activation..." -ForegroundColor Yellow
    cmd /c venv\Scripts\activate.bat
} else {
    Write-Host "ERROR: Could not find activation script!" -ForegroundColor Red
    exit 1
}

# Check if packages are installed
Write-Host "Checking dependencies..." -ForegroundColor Yellow
$uvicornInstalled = python -c "import uvicorn" 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to install dependencies!" -ForegroundColor Red
        exit 1
    }
    Write-Host "Dependencies installed!" -ForegroundColor Green
} else {
    Write-Host "Dependencies already installed!" -ForegroundColor Green
}

# Start server
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting server on http://localhost:8000" -ForegroundColor Cyan
Write-Host "Press CTRL+C to stop" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

uvicorn app.main:app --reload --port 8000

