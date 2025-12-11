# Quick Start - PowerShell Commands

## Step 1: Create Virtual Environment (if not exists)

```powershell
python -m venv venv
```

## Step 2: Activate Virtual Environment

**Copy and paste this EXACT command:**

```powershell
.\venv\Scripts\Activate.ps1
```

**OR if that doesn't work, use:**

```powershell
cmd /c venv\Scripts\activate.bat
```

## Step 3: Install Packages

```powershell
pip install -r requirements.txt
```

## Step 4: Run Server

```powershell
uvicorn app.main:app --reload --port 8000
```

---

## If You Get "Execution Policy" Error

Run this ONCE (allows scripts to run):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again:

```powershell
.\venv\Scripts\Activate.ps1
```

---

## Complete Command Sequence

```powershell
# Navigate to backend folder
cd resume-analyzer-backend

# Create venv (if needed)
python -m venv venv

# Activate (choose one method)
.\venv\Scripts\Activate.ps1
# OR
cmd /c venv\Scripts\activate.bat

# Install packages
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload --port 8000
```

