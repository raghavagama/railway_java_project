# Fix: "uvicorn is not recognized" Error

## The Problem
The error means either:
1. Virtual environment is NOT activated, OR
2. Packages are NOT installed

## The Solution

### Step 1: Navigate to Backend Folder
```powershell
cd resume-analyzer-backend
```

### Step 2: Activate Virtual Environment

**IMPORTANT: You MUST see `(venv)` in your prompt after this!**

**Method 1 - Using cmd (Recommended):**
```powershell
cmd /c venv\Scripts\activate.bat
```

**Method 2 - PowerShell script:**
```powershell
.\venv\Scripts\Activate.ps1
```

**After activation, your prompt should look like:**
```
(venv) PS C:\Users\...\resume-analyzer-backend>
```

**If you DON'T see `(venv)`, the activation failed!**

### Step 3: Verify Activation

Check if Python is from venv:
```powershell
python --version
where python
```

The `where python` should show a path with `venv` in it.

### Step 4: Install Packages

**Only run this if packages are not installed:**
```powershell
pip install -r requirements.txt
```

Wait for it to complete. You should see:
```
Successfully installed fastapi-... uvicorn-... etc.
```

### Step 5: Verify uvicorn is Installed

```powershell
pip list | findstr uvicorn
```

You should see `uvicorn` in the list.

### Step 6: Start Server

```powershell
uvicorn app.main:app --reload --port 8000
```

---

## Complete Sequence (Copy-Paste All)

```powershell
# 1. Navigate
cd resume-analyzer-backend

# 2. Activate (you MUST see (venv) after this!)
cmd /c venv\Scripts\activate.bat

# 3. Install packages (if not already installed)
pip install -r requirements.txt

# 4. Start server
uvicorn app.main:app --reload --port 8000
```

---

## Common Mistakes

### ❌ Wrong: Running uvicorn without activation
```powershell
uvicorn app.main:app --reload --port 8000
# Error: uvicorn not recognized
```

### ✅ Correct: Activate first, then run
```powershell
cmd /c venv\Scripts\activate.bat
uvicorn app.main:app --reload --port 8000
```

---

## Quick Check: Is venv activated?

**Before running uvicorn, check your prompt:**

❌ **NOT activated:**
```
PS C:\Users\...\resume-analyzer-backend>
```

✅ **Activated:**
```
(venv) PS C:\Users\...\resume-analyzer-backend>
```

**If you don't see `(venv)`, activate it again!**

---

## Alternative: Use Python Module Syntax

If activation doesn't work, you can run uvicorn directly:

```powershell
cd resume-analyzer-backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

This uses the venv's Python directly without needing activation.

