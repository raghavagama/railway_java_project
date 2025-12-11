# How to Test the Resume Analyzer

## Prerequisites

1. **Backend dependencies installed** (Python packages)
2. **Frontend dependencies installed** (Node packages)
3. **Both servers running simultaneously**

---

## Step-by-Step Testing Guide

### 1. Start the Backend Server

Open a terminal and run:

```bash
# Navigate to backend directory
cd resume-analyzer-backend

# Activate virtual environment (Windows)
venv\Scripts\activate

# Start the FastAPI server
uvicorn app.main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

**Test backend is running:**
- Open browser: http://localhost:8000
- Should see: `{"message": "Resume Analyzer API is running"}`

---

### 2. Start the Frontend Server

Open a **NEW terminal** (keep backend running) and run:

```bash
# Navigate to project root
cd C:\Users\Raghavendra Priya G\projrcts

# Start Vite dev server
cmd /c npm run dev
```

**Expected output:**
```
VITE v5.4.21  ready in XXX ms
➜  Local:   http://localhost:5173/
```

**Test frontend is running:**
- Open browser: http://localhost:5173
- Should see the "Resume Score Analyzer" interface

---

### 3. Test via Frontend UI

1. **Open the app**: http://localhost:5173

2. **Upload a resume file:**
   - Click "Upload resumes (PDF / DOCX / TXT)"
   - Select one or more resume files (PDF, DOCX, or TXT)
   - Click "Analyze Resumes" button

3. **Wait for analysis:**
   - You'll see "Analyzing resumes… please wait."
   - The backend processes the file(s)

4. **View results:**
   - Results appear in the table below
   - Each resume shows:
     - File name
     - Score (out of 100)
     - Strengths (green checkmarks)
     - Suggestions (improvement tips)

---

### 4. Test via Swagger UI (API Testing)

1. **Open Swagger UI**: http://localhost:8000/docs

2. **Test the `/analyze-bulk` endpoint:**
   - Find `POST /analyze-bulk` endpoint
   - Click "Try it out"
   - Click "Choose Files" and select a resume file
   - Click "Execute"
   - See the response with scores and suggestions

---

### 5. Test with cURL (Command Line)

```bash
curl -X POST "http://localhost:8000/analyze-bulk" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "files=@path/to/your/resume.pdf"
```

---

## Expected Results

### Successful Response Example:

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
      "Good technical skills mentioned: python, react, javascript.",
      "Uses bullet points in experience, which is good."
    ],
    "suggestions": [
      "Missing sections: education, projects.",
      "Start bullet points with action verbs (Developed, Implemented, Designed, etc.).",
      "Consider adding a GitHub/GitLab link to show your projects."
    ]
  }
]
```

---

## Troubleshooting

### Backend not starting?
- Check if port 8000 is already in use
- Verify virtual environment is activated
- Check if all packages are installed: `pip list`

### Frontend not connecting to backend?
- Verify backend is running on port 8000
- Check browser console (F12) for CORS errors
- Verify CORS origins in `app/main.py` include `http://localhost:5173`

### No results showing?
- Check browser console for errors
- Verify file format is supported (PDF, DOCX, TXT)
- Check backend terminal for error messages

### Files not uploading?
- Check file size (very large files might timeout)
- Verify file format matches accepted types
- Check network tab in browser DevTools

---

## Quick Test Checklist

- [ ] Backend server running on port 8000
- [ ] Frontend server running on port 5173
- [ ] Can access http://localhost:8000 (shows API message)
- [ ] Can access http://localhost:5173 (shows UI)
- [ ] Can upload a resume file via UI
- [ ] Results appear in the table
- [ ] Scores and suggestions are displayed correctly

---

## Sample Test Files

You can create simple test files:

**test-resume.txt:**
```
John Doe
Software Engineer

SUMMARY
Experienced software developer with 5 years in web development.

SKILLS
- Python
- JavaScript
- React
- Node.js

EXPERIENCE
Software Engineer | ABC Corp | 2020-2023
- Developed web applications using React
- Implemented REST APIs
- Led a team of 3 developers

EDUCATION
BS Computer Science | University XYZ | 2015-2019
```

Save this as a `.txt` file and upload it to test!


