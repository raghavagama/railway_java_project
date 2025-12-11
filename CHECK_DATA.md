# How to Check All Data in Your Resume Analyzer

## 🔍 Methods to Check Data

### 1. Browser Developer Tools (Frontend Data)

**Open Developer Tools:**
- Press `F12` or `Right-click → Inspect`
- Or `Ctrl + Shift + I` (Windows)

#### A. Console Tab - See JavaScript Data
- **What it shows:**
  - Console logs (`console.log()`)
  - Errors and warnings
  - API request/response data
  - Network errors

**To see API responses:**
```javascript
// Add this temporarily to ResumeUpload.tsx to log data:
console.log("Response data:", response.data);
```

#### B. Network Tab - See All API Calls
1. Open **Network** tab
2. Upload a resume
3. Look for request to `/analyze-bulk`
4. Click on it to see:
   - **Request**: What was sent (files, headers)
   - **Response**: What was received (JSON data)
   - **Headers**: Request/response headers
   - **Timing**: How long it took

**To see response data:**
- Click the request → **Response** tab
- You'll see the JSON with scores, breakdown, strengths, suggestions

#### C. Application Tab - See Stored Data
- **Local Storage**: Check if any data is stored
- **Session Storage**: Check session data
- **Cookies**: Check authentication cookies (if any)

---

### 2. Railway Dashboard (Backend Data)

#### A. View Logs
1. Go to https://railway.app
2. Select your backend project
3. Click **"Deployments"** tab
4. Click on latest deployment
5. Click **"View Logs"**

**What you'll see:**
- Server startup messages
- Request logs (when files are uploaded)
- Error messages
- Processing information

#### B. View Metrics
1. In Railway dashboard
2. Click **"Metrics"** tab
3. See:
   - CPU usage
   - Memory usage
   - Network traffic
   - Request count

#### C. Environment Variables
1. Click **"Variables"** tab
2. See all environment variables:
   - `FRONTEND_URL`
   - `PORT` (auto-set)
   - Any custom variables

---

### 3. Vercel Dashboard (Frontend Data)

#### A. View Logs
1. Go to https://vercel.com
2. Select your project
3. Click **"Deployments"**
4. Click on a deployment
5. Click **"View Function Logs"**

**What you'll see:**
- Build logs
- Runtime errors
- Console output

#### B. View Analytics
1. Click **"Analytics"** tab
2. See:
   - Page views
   - Unique visitors
   - Performance metrics
   - Geographic data

#### C. Environment Variables
1. Click **"Settings"** → **"Environment Variables"**
2. See:
   - `VITE_API_URL` (your backend URL)
   - Any other variables

---

### 4. API Documentation (Swagger UI)

**View API Structure:**
1. Go to: `https://your-backend.railway.app/docs`
2. See all available endpoints
3. Test endpoints directly
4. See request/response schemas

**Test and See Data:**
1. Click `POST /analyze-bulk`
2. Click **"Try it out"**
3. Upload a file
4. Click **"Execute"**
5. See the **Response** with all data:
   - `id`
   - `fileName`
   - `score`
   - `breakdown` (structure, skillMatch, experience, language, ats)
   - `strengths` (array)
   - `suggestions` (array)

---

### 5. Add Logging to Your Code

#### A. Frontend Logging

Add to `src/components/ResumeUpload.tsx`:

```typescript
const handleSubmit = async (e: React.FormEvent) => {
  // ... existing code ...
  
  try {
    console.log("Uploading files:", Array.from(files).map(f => f.name));
    console.log("FormData:", formData);
    
    const response = await axios.post<ResumeResult[]>(
      `${API_URL}/analyze-bulk`,
      formData,
      // ...
    );
    
    console.log("API Response:", response.data);
    console.log("Response Status:", response.status);
    
    onResults(response.data);
  } catch (err: any) {
    console.error("Error details:", err);
    console.error("Error response:", err?.response?.data);
    // ...
  }
};
```

#### B. Backend Logging

Add to `resume-analyzer-backend/app/main.py`:

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.post("/analyze-bulk", response_model=List[ResumeResult])
async def analyze_bulk(files: List[UploadFile] = File(...)):
    logger.info(f"Received {len(files)} file(s)")
    
    results: List[ResumeResult] = []
    
    for file in files:
        logger.info(f"Processing file: {file.filename}, size: {file.size}")
        
        data = await file.read()
        text = extract_text_from_file_bytes(file.filename, data)
        
        logger.info(f"Extracted {len(text)} characters from {file.filename}")
        
        result = analyze_resume_text(file.filename, text)
        
        logger.info(f"Analysis complete - Score: {result.score}, File: {file.filename}")
        logger.info(f"Strengths: {result.strengths}")
        logger.info(f"Suggestions: {result.suggestions}")
        
        results.append(result)
    
    logger.info(f"Returning {len(results)} result(s)")
    return results
```

---

### 6. Check Database (If You Add One Later)

If you add a database (SQLite, PostgreSQL, etc.):

**SQLite (local file):**
```python
import sqlite3

conn = sqlite3.connect('resumes.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM results")
all_data = cursor.fetchall()
print(all_data)
```

**PostgreSQL (Railway):**
- Use Railway's database service
- Connect with psql or a GUI tool
- Query: `SELECT * FROM results;`

---

### 7. Export Data

#### A. Export from Frontend

Add export button to download results:

```typescript
const exportData = () => {
  const dataStr = JSON.stringify(results, null, 2);
  const dataBlob = new Blob([dataStr], { type: 'application/json' });
  const url = URL.createObjectURL(dataBlob);
  const link = document.createElement('a');
  link.href = url;
  link.download = 'resume-analysis-results.json';
  link.click();
};
```

#### B. Export from Backend

Add endpoint to get all results:

```python
@app.get("/results")
async def get_all_results():
    # Return all stored results
    return {"results": all_results, "count": len(all_results)}
```

---

## 🔍 Quick Data Check Commands

### Check Backend is Working
```bash
curl https://your-backend.railway.app
```

### Test API Endpoint
```bash
curl -X POST https://your-backend.railway.app/analyze-bulk \
  -F "files=@test-resume.txt"
```

### Check Frontend Environment
Open browser console and type:
```javascript
console.log(import.meta.env.VITE_API_URL);
```

---

## 📊 Data Flow Visualization

```
User Uploads File
    ↓
Frontend (Vercel)
    ↓ (sends FormData)
Backend API (Railway)
    ↓ (processes file)
Resume Analyzer
    ↓ (extracts text, scores)
Returns JSON Response
    ↓
Frontend Displays Results
```

**Check each step:**
1. **Frontend**: Browser Network tab
2. **Backend**: Railway logs
3. **Response**: Network tab → Response
4. **Display**: Browser console

---

## 🛠️ Debugging Tools

### Browser Extensions
- **React Developer Tools**: Inspect React components
- **Redux DevTools**: If using Redux
- **Vue DevTools**: If using Vue

### API Testing Tools
- **Postman**: Test API endpoints
- **Insomnia**: Alternative to Postman
- **curl**: Command line testing
- **Swagger UI**: Built-in at `/docs`

---

## 📝 Summary

**To check all data:**

1. **Frontend Data**: Browser DevTools (F12) → Network/Console tabs
2. **Backend Data**: Railway Dashboard → Logs
3. **API Data**: Swagger UI at `/docs`
4. **Environment**: Vercel/Railway → Settings → Variables
5. **Metrics**: Railway/Vercel → Analytics/Metrics tabs

**Most Important:**
- **Network Tab** in browser shows all API requests/responses
- **Railway Logs** show backend processing
- **Swagger UI** lets you test and see exact data structure

