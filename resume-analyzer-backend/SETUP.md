# Quick Setup Guide for Windows PowerShell

## Step 1: Create Virtual Environment

```powershell
python -m venv venv
```

## Step 2: Activate Virtual Environment

**Option A - PowerShell script (recommended):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Option B - If you get execution policy error:**
```powershell
# First, allow scripts to run (one-time setup)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate
.\venv\Scripts\Activate.ps1
```

**Option C - Use cmd instead:**
```powershell
cmd /c venv\Scripts\activate.bat
```

You should see `(venv)` appear at the start of your prompt.

## Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

## Step 4: Run the Server

```powershell
uvicorn app.main:app --reload --port 8000
```

## Troubleshooting

### "Execution policy" error?
Run this once:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### "venv module not found"?
Make sure Python is installed and in your PATH. Test with:
```powershell
python --version
```

### Still having issues?
Use the cmd method:
```powershell
cmd /c venv\Scripts\activate.bat
```

