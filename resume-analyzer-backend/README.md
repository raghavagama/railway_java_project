# Resume Analyzer Backend

FastAPI backend for analyzing resumes and providing scores with suggestions.

## Setup Instructions

### 1. Create Virtual Environment (Windows)

```bash
python -m venv venv
```

**Then activate it:**

**For PowerShell:**
```powershell
venv\Scripts\Activate.ps1
```

**OR if you get an execution policy error, use:**
```powershell
.\venv\Scripts\Activate.ps1
```

**OR use cmd instead:**
```bash
cmd /c venv\Scripts\activate.bat
```

**If PowerShell blocks scripts, run this first (one-time):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

You'll see `(venv)` at the start of your terminal line.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Server

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at:
- **API Root**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **Alternative Docs (ReDoc)**: http://localhost:8000/redoc

### 4. Test the API

Visit http://localhost:8000 in your browser - you should see:
```json
{"message": "Resume Analyzer API is running"}
```

### 5. Connect Frontend

Make sure your React frontend is running on http://localhost:5173. The backend is configured to accept CORS requests from the frontend.

## API Endpoints

### POST /analyze-bulk

Upload one or more resume files (PDF, DOCX, TXT) and get analysis results.

**Request**: Multipart form data with `files` field
**Response**: Array of `ResumeResult` objects with scores, breakdown, strengths, and suggestions

## Project Structure

```
resume-analyzer-backend/
  venv/              # Virtual environment (create this)
  requirements.txt   # Python dependencies
  app/
    __init__.py
    main.py          # FastAPI app and endpoints
    models.py        # Pydantic models
    resume_analyzer.py  # Text extraction and scoring logic
```


