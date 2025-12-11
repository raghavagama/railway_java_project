# Quick Guide: How to Check All Data

## 🚀 Fastest Ways to See Data

### 1. Browser Console (Easiest)

**Open your deployed frontend:**
1. Go to your Vercel URL
2. Press `F12` (or Right-click → Inspect)
3. Click **Console** tab
4. Upload a resume
5. **See all data logged automatically!**

You'll see:
- ✅ Files selected
- ✅ API request details
- ✅ Full response data
- ✅ Each result with score, breakdown, strengths, suggestions

### 2. Network Tab (See API Calls)

1. Open DevTools (`F12`)
2. Click **Network** tab
3. Upload a resume
4. Find the request to `/analyze-bulk`
5. Click it → **Response** tab
6. **See the complete JSON data!**

### 3. Railway Logs (Backend Data)

1. Go to https://railway.app
2. Click your backend project
3. Click **"Deployments"** → Latest deployment
4. Click **"View Logs"**
5. **See all backend processing:**
   - Files received
   - Text extraction
   - Analysis results
   - Scores and breakdowns

### 4. Swagger UI (Test API Directly)

1. Go to: `https://your-backend.railway.app/docs`
2. Click `POST /analyze-bulk`
3. Click **"Try it out"**
4. Upload a file
5. Click **"Execute"**
6. **See the exact response data!**

---

## 📊 What Data You Can See

### Frontend (Browser)
- ✅ Files being uploaded
- ✅ API URL being called
- ✅ Request payload
- ✅ Response data (full JSON)
- ✅ Each result's details:
  - ID
  - File name
  - Score
  - Breakdown (structure, skills, experience, language, ATS)
  - Strengths array
  - Suggestions array

### Backend (Railway Logs)
- ✅ Number of files received
- ✅ File names and sizes
- ✅ Text extraction progress
- ✅ Analysis results
- ✅ Scores for each resume
- ✅ Breakdown details
- ✅ Strengths and suggestions

---

## 🔍 Step-by-Step: Check Complete Data Flow

### Step 1: Open Frontend
- Go to your Vercel URL
- Open DevTools (`F12`)

### Step 2: Upload Resume
- Select a file
- Click "Analyze Resumes"

### Step 3: Check Console Tab
- See all logged data
- Files, requests, responses

### Step 4: Check Network Tab
- See the API call
- View request/response
- See headers

### Step 5: Check Railway Logs
- See backend processing
- See analysis details

---

## 💡 Pro Tips

1. **Keep Console Open**: All data is logged automatically
2. **Use Network Tab**: See exact API communication
3. **Check Railway Logs**: See backend processing in real-time
4. **Use Swagger**: Test API without frontend

---

## 🎯 Quick Commands

### Check if backend is running:
```bash
curl https://your-backend.railway.app
```

### Test API directly:
```bash
curl -X POST https://your-backend.railway.app/analyze-bulk \
  -F "files=@test-resume.txt"
```

### Check frontend environment:
Open browser console, type:
```javascript
console.log(import.meta.env.VITE_API_URL);
```

---

**All data is now logged automatically!** Just open the browser console and you'll see everything! 🎉

