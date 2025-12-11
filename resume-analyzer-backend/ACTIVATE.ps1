# Quick activation script for PowerShell
# Run this file: .\ACTIVATE.ps1

Write-Host "Activating virtual environment..." -ForegroundColor Green

# Try to activate using PowerShell script
if (Test-Path "venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
} elseif (Test-Path "venv\Scripts\activate.bat") {
    Write-Host "Using batch file activation..." -ForegroundColor Yellow
    cmd /c venv\Scripts\activate.bat
} else {
    Write-Host "ERROR: Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please create it first: python -m venv venv" -ForegroundColor Yellow
    exit 1
}

Write-Host "Virtual environment activated! You should see (venv) in your prompt." -ForegroundColor Green

