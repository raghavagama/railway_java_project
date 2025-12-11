# How to Test the Backend

## Prerequisites

1. Virtual environment created and activated
2. Dependencies installed
3. Backend server running

---

## Step 1: Start the Backend Server

### Create and Activate Virtual Environment

```powershell
# Navigate to backend folder
cd resume-analyzer-backend

# Create venv (if not exists)
python -m venv venv

# Activate (use ONE of these methods)
.\venv\Scripts\Activate.ps1
# OR if that fails:
cmd /c venv\Scripts\activate.bat
```

### Install Dependencies

```powershell
pip install -r requirements.txt
```

### Start Server

```powershell
uvicorn app.main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

---

## Step 2: Test Methods

### Method 1: Test Root Endpoint (Easiest)

**Open in browser:**
```
http://localhost:8000
```

**Expected response:**
```json
{"message": "Resume Analyzer API is running"}
```

✅ **If you see this, your backend is working!**

---

### Method 2: Test via Swagger UI (Recommended)

**Open in browser:**
```
http://localhost:8000/docs
```

**Steps:**
1. You'll see the Swagger UI interface
2. Find `POST /analyze-bulk` endpoint
3. Click "Try it out"
4. Click "Choose Files" button
5. Select a resume file (PDF, DOCX, or TXT)
6. Click "Execute"
7. See the response with scores and suggestions

**Expected response:**
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "fileName": "resume.pdf",
    "score": 72.5,
    "breakdown": {
      "structure": 16.0,
      "skillMatch": 18.5,
      "experience": 20.0,
      "language": 12.0,
      "ats": 8.0
    },
    "strengths": [
      "Has good structure: sections found - summary, skills, experience.",
      "Good technical skills mentioned: python, react, javascript."
    ],
    "suggestions": [
      "Missing sections: education, projects.",
      "Start bullet points with action verbs."
    ]
  }
]
```

---

### Method 3: Test via cURL (Command Line)

**Single file:**
```powershell
curl -X POST "http://localhost:8000/analyze-bulk" `
  -H "accept: application/json" `
  -H "Content-Type: multipart/form-data" `
  -F "files=@C:\path\to\your\resume.pdf"
```

**Multiple files:**
```powershell
curl -X POST "http://localhost:8000/analyze-bulk" `
  -H "accept: application/json" `
  -F "files=@resume1.pdf" `
  -F "files=@resume2.docx"
```

---

### Method 4: Test via Python Script

Create a file `test_backend.py`:

```python
import requests

# Test root endpoint
response = requests.get("http://localhost:8000/")
print("Root endpoint:", response.json())

# Test analyze endpoint
files = {"files": open("test-resume.txt", "rb")}
response = requests.post("http://localhost:8000/analyze-bulk", files=files)
print("\nAnalysis result:")
print(response.json())
```

Run:
```powershell
python test_backend.py
```

---

### Method 5: Test from Frontend

1. **Start backend** (port 8000)
2. **Start frontend** (port 5173)
3. **Open browser**: http://localhost:5173
4. **Upload a resume file**
5. **Click "Analyze Resumes"**
6. **See results in the table**

---

## Step 3: Create a Test Resume File

Create `test-resume.txt` in the backend folder:

```
John Doe
Software Engineer
Email: john@example.com
Phone: 123-456-7890

SUMMARY
Experienced software developer with 5 years in web development.
Strong background in Python, JavaScript, and React.

SKILLS
- Python
- JavaScript
- React
- Node.js
- SQL
- Git

EXPERIENCE
Software Engineer | ABC Corp | 2020-2023
- Developed web applications using React and Node.js
- Implemented REST APIs with FastAPI
- Led a team of 3 developers
- Improved application performance by 40%

EDUCATION
BS Computer Science | University XYZ | 2015-2019
GPA: 3.8/4.0

PROJECTS
E-commerce Platform
- Built full-stack application with React and Python
- Implemented payment integration
- Deployed on AWS
```

---

## Troubleshooting

### Backend not starting?
- Check if port 8000 is already in use
- Verify virtual environment is activated (you should see `(venv)` in prompt)
- Check if all packages are installed: `pip list`

### "Module not found" errors?
- Make sure virtual environment is activated
- Reinstall packages: `pip install -r requirements.txt`

### CORS errors from frontend?
- Verify backend is running on port 8000
- Check `app/main.py` has CORS configured for `http://localhost:5173`

### File upload errors?
- Check file format (PDF, DOCX, TXT only)
- Verify file is not corrupted
- Check backend terminal for error messages

---

## Quick Test Checklist

- [ ] Backend server running (see "Uvicorn running" message)
- [ ] Can access http://localhost:8000 (shows API message)
- [ ] Can access http://localhost:8000/docs (Swagger UI loads)
- [ ] Can upload file via Swagger UI
- [ ] Get JSON response with scores and suggestions
- [ ] Frontend can connect (if testing full stack)

---

## Expected Test Results

For a well-structured resume, you should see:
- **Score**: 60-90 (out of 100)
- **Breakdown**: Scores for structure, skills, experience, language, ATS
- **Strengths**: Positive feedback
- **Suggestions**: Improvement recommendations

For a minimal resume, you should see:
- **Score**: 20-50
- **More suggestions**: Missing sections, skills, etc.

