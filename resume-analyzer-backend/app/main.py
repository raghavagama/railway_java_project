import os
import sys
import logging
from typing import List

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .models import ResumeResult
from .resume_analyzer import extract_text_from_file_bytes, analyze_resume_text

# Configure logging - Railway captures stdout/stderr
# Use both logging and print to ensure visibility
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)],
    force=True
)
logger = logging.getLogger(__name__)

# Log startup
print("=" * 50, file=sys.stdout, flush=True)
print("🚀 Resume Analyzer API Starting...", file=sys.stdout, flush=True)
print("=" * 50, file=sys.stdout, flush=True)
logger.info("Resume Analyzer API starting...")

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
    print(f"✅ Frontend URL configured: {FRONTEND_URL}", file=sys.stdout, flush=True)
    logger.info(f"Frontend URL configured: {FRONTEND_URL}")

# More permissive CORS - allow all Vercel domains
# This regex matches ALL Vercel domains including preview deployments:
# - https://anything.vercel.app
# - https://anything-anything-anything.vercel.app
# - https://anything-anything-anything-anything.vercel.app
# - https://anything-anything-anything-anything-anything.vercel.app
cors_regex = r"https://.*\.vercel\.app"

print(f"✅ CORS origins configured: {origins}", file=sys.stdout, flush=True)
print(f"✅ CORS regex pattern: {cors_regex}", file=sys.stdout, flush=True)
logger.info(f"CORS origins: {origins}")
logger.info(f"CORS regex pattern: {cors_regex}")

# Add explicit Vercel production domain if provided via env var
VERCEL_URL = os.getenv("VERCEL_URL", "")
if VERCEL_URL:
    origins.append(VERCEL_URL)
    print(f"✅ Vercel URL added: {VERCEL_URL}", file=sys.stdout, flush=True)
    logger.info(f"Vercel URL added: {VERCEL_URL}")

# Configure CORS middleware with maximum permissiveness for Vercel
# This allows ALL origins matching the regex pattern
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_origin_regex=cors_regex,  # Allow ALL Vercel subdomains (production + preview)
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "HEAD", "PATCH"],  # Explicitly allow all methods
    allow_headers=["*"],  # Allow all headers
    expose_headers=["*"],  # Expose all headers
)

# Log CORS configuration for debugging
print(f"🔒 CORS Middleware configured:", file=sys.stdout, flush=True)
print(f"   - Allowed origins: {origins}", file=sys.stdout, flush=True)
print(f"   - Regex pattern: {cors_regex}", file=sys.stdout, flush=True)
print(f"   - Methods: GET, POST, PUT, DELETE, OPTIONS, HEAD, PATCH", file=sys.stdout, flush=True)
logger.info(f"CORS Middleware configured with origins: {origins}, regex: {cors_regex}")


@app.get("/")
def root():
    print("📡 GET / - Root endpoint accessed", file=sys.stdout, flush=True)
    logger.info("Root endpoint accessed")
    return {"message": "Resume Analyzer API is running"}


@app.post("/analyze-bulk", response_model=List[ResumeResult])
async def analyze_bulk(files: List[UploadFile] = File(...)):
    print(f"\n{'='*50}", file=sys.stdout, flush=True)
    print(f"📥 POST /analyze-bulk - Received {len(files)} file(s)", file=sys.stdout, flush=True)
    print(f"{'='*50}", file=sys.stdout, flush=True)
    logger.info(f"Received request to analyze {len(files)} file(s)")
    
    if not files:
        print("❌ No files uploaded", file=sys.stdout, flush=True)
        logger.warning("No files uploaded")
        raise HTTPException(status_code=400, detail="No files uploaded.")

    results: List[ResumeResult] = []

    for idx, file in enumerate(files, 1):
        print(f"\n📄 File {idx}/{len(files)}: {file.filename}", file=sys.stdout, flush=True)
        print(f"   Size: {file.size} bytes", file=sys.stdout, flush=True)
        print(f"   Type: {file.content_type}", file=sys.stdout, flush=True)
        logger.info(f"Processing file: {file.filename}, size: {file.size} bytes, type: {file.content_type}")
        
        # Read entire file into memory
        data = await file.read()
        
        print(f"   ✅ Read {len(data)} bytes", file=sys.stdout, flush=True)
        logger.info(f"File read: {len(data)} bytes")

        if not data:
            print(f"   ❌ File is empty", file=sys.stdout, flush=True)
            logger.error(f"File {file.filename} is empty")
            raise HTTPException(
                status_code=400,
                detail=f"File {file.filename} is empty.",
            )

        try:
            print(f"   🔍 Extracting text...", file=sys.stdout, flush=True)
            logger.info(f"Extracting text from {file.filename}...")
            text = extract_text_from_file_bytes(file.filename, data)
            print(f"   ✅ Extracted {len(text)} characters", file=sys.stdout, flush=True)
            logger.info(f"Extracted {len(text)} characters from {file.filename}")
            
            if not text.strip():
                print(f"   ❌ No text extracted", file=sys.stdout, flush=True)
                logger.error(f"Could not extract text from {file.filename}")
                raise ValueError("Could not extract text from file.")
        except Exception as ex:
            print(f"   ❌ Error: {str(ex)}", file=sys.stdout, flush=True)
            logger.error(f"Error extracting text from {file.filename}: {ex}")
            raise HTTPException(
                status_code=500,
                detail=f"Failed to extract text from {file.filename}: {ex}",
            )

        print(f"   🧮 Analyzing resume...", file=sys.stdout, flush=True)
        logger.info(f"Analyzing resume: {file.filename}...")
        result = analyze_resume_text(file.filename, text)
        
        print(f"   ✅ Analysis complete!", file=sys.stdout, flush=True)
        print(f"      Score: {result.score}/100", file=sys.stdout, flush=True)
        print(f"      Breakdown:", file=sys.stdout, flush=True)
        print(f"        - Structure: {result.breakdown.structure}", file=sys.stdout, flush=True)
        print(f"        - Skill Match: {result.breakdown.skillMatch}", file=sys.stdout, flush=True)
        print(f"        - Experience: {result.breakdown.experience}", file=sys.stdout, flush=True)
        print(f"        - Language: {result.breakdown.language}", file=sys.stdout, flush=True)
        print(f"        - ATS: {result.breakdown.ats}", file=sys.stdout, flush=True)
        print(f"      Strengths: {len(result.strengths)} items", file=sys.stdout, flush=True)
        print(f"      Suggestions: {len(result.suggestions)} items", file=sys.stdout, flush=True)
        
        logger.info(f"Analysis complete for {file.filename}:")
        logger.info(f"   Score: {result.score}/100")
        logger.info(f"   Breakdown: {result.breakdown}")
        logger.info(f"   Strengths: {result.strengths}")
        logger.info(f"   Suggestions: {result.suggestions}")
        
        results.append(result)

    print(f"\n📤 Returning {len(results)} result(s)", file=sys.stdout, flush=True)
    print(f"{'='*50}\n", file=sys.stdout, flush=True)
    logger.info(f"Returning {len(results)} result(s)")
    return results

