# Complete Setup and Run Guide

## Problem: Virtual Environment Not Found

The error "The system cannot find the path specified" means the virtual environment doesn't exist yet.

## Solution: Complete Setup Steps

### Step 1: Create Virtual Environment

```powershell
cd resume-analyzer-backend
python -m venv venv
```

Wait for it to complete (may take 30-60 seconds).

### Step 2: Activate Virtual Environment

**Option A - PowerShell (recommended):**
```powershell
.\venv\Scripts\Activate.ps1
```

**If you get execution policy error, run this first:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Option B - Use cmd (always works):**
```powershell
cmd /c venv\Scripts\activate.bat
```

**You should see `(venv)` at the start of your prompt!**

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

This will install:
- fastapi
- uvicorn
- python-multipart
- pdfplumber
- python-docx
- scikit-learn
- numpy

Wait for installation to complete (may take 2-5 minutes).

### Step 4: Start the Server

```powershell
uvicorn app.main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

### Step 5: Test It

Open in browser: **http://localhost:8000**

You should see:
```json
{"message": "Resume Analyzer API is running"}
```

---

## Quick Method: Use the Script

I created a script that does everything automatically:

```powershell
cd resume-analyzer-backend
.\START_SERVER.ps1
```

This script will:
1. Create venv if it doesn't exist
2. Activate it
3. Install dependencies if needed
4. Start the server

---

## Complete Command Sequence (Copy-Paste)

```powershell
# Navigate to backend
cd resume-analyzer-backend

# Create venv
python -m venv venv

# Activate (choose one)
.\venv\Scripts\Activate.ps1
# OR
cmd /c venv\Scripts\activate.bat

# Install packages
pip install -r requirements.txt

# Start server
uvicorn app.main:app --reload --port 8000
```

---

## Troubleshooting

### "python is not recognized"
- Python is not installed or not in PATH
- Install Python from python.org
- Make sure to check "Add Python to PATH" during installation

### "Execution policy" error
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "pip is not recognized"
- Make sure virtual environment is activated
- You should see `(venv)` in your prompt

### Port 8000 already in use
- Change port: `uvicorn app.main:app --reload --port 8001`
- Or close the program using port 8000

---

## Verify Installation

After activating venv, check:

```powershell
# Should show Python from venv
python --version

# Should show packages installed
pip list
```

You should see `fastapi`, `uvicorn`, etc. in the list.

