# Install Packages and Run Server

## You're Already in the Backend Folder! ✅

Since you're already in `resume-analyzer-backend`, just run these commands:

## Step 1: Install Packages

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

**Wait for this to complete** (may take 2-5 minutes). You'll see:
```
Successfully installed fastapi-... uvicorn-... pdfplumber-... etc.
```

## Step 2: Start the Server

```powershell
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

## Step 3: Test It

Open browser: **http://localhost:8000**

---

## Complete Command (Copy-Paste)

```powershell
# Install packages
.\venv\Scripts\python.exe -m pip install -r requirements.txt

# Start server
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

---

## Or Use the Script

```powershell
.\run.ps1
```

This does everything automatically!

