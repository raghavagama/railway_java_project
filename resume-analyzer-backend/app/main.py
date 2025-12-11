import os
from typing import List

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .models import ResumeResult
from .resume_analyzer import extract_text_from_file_bytes, analyze_resume_text

app = FastAPI(title="Resume Analyzer API")

# CORS configuration - allows localhost and production URLs
# Set FRONTEND_URL environment variable in production
FRONTEND_URL = os.getenv("FRONTEND_URL", "")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

# Add production frontend URL if provided
if FRONTEND_URL:
    origins.append(FRONTEND_URL)

# Allow common deployment platforms
origins.extend([
    "https://*.vercel.app",
    "https://*.railway.app",
    "https://*.render.com",
])

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Resume Analyzer API is running"}


@app.post("/analyze-bulk", response_model=List[ResumeResult])
async def analyze_bulk(files: List[UploadFile] = File(...)):
    if not files:
        raise HTTPException(status_code=400, detail="No files uploaded.")

    results: List[ResumeResult] = []

    for file in files:
        # Read entire file into memory
        data = await file.read()

        if not data:
            raise HTTPException(
                status_code=400,
                detail=f"File {file.filename} is empty.",
            )

        try:
            text = extract_text_from_file_bytes(file.filename, data)
            if not text.strip():
                raise ValueError("Could not extract text from file.")
        except Exception as ex:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to extract text from {file.filename}: {ex}",
            )

        result = analyze_resume_text(file.filename, text)
        results.append(result)

    return results


