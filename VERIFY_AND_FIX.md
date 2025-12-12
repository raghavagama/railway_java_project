# Verify and Fix CORS - Step by Step

## Current Error
CORS error from: `https://projrcts-kpe1lttor-raghavagama-5013s-projects.vercel.app`
To: `https://projrcts-production.up.railway.app/analyze-bulk`

## Root Cause
Railway is running **old code** without CORS configuration.

## Quick Verification (2 minutes)

### 1. Check if Backend Responds
Visit: https://projrcts-production.up.railway.app/

**Should see:** `{"message":"Resume Analyzer API is running"}`
**If error:** Backend might be down

### 2. Check Railway Connection to GitHub
1. Railway → Project → Service → **Settings**
2. Look for **"Source"** section
3. **Question:** Do you see a GitHub repository listed?
   - ✅ **YES** → Go to Step 3
   - ❌ **NO** → You need to connect GitHub (see below)

### 3. Check if Code is on GitHub
1. Go to: https://github.com
2. Do you have a repository with your code?
   - ✅ **YES** → Check if it has the latest code
   - ❌ **NO** → You need to push code (see below)

---

## Fix Based on What You Find

### Scenario 1: No GitHub Repository Yet

**Action:** Push code to GitHub

1. **Install GitHub Desktop:** https://desktop.github.com
2. **Create GitHub repo:** https://github.com/new
   - Name: `resume-analyzer`
   - Don't initialize with README
3. **Push code:**
   - GitHub Desktop → Add Local Repository
   - Select: `C:\Users\Raghavendra Priya G\projrcts`
   - Commit: "Fix CORS"
   - Publish repository
4. **Then:** Connect Railway (see Scenario 2)

---

### Scenario 2: GitHub Repo Exists, But Railway NOT Connected

**Action:** Connect Railway to GitHub

1. **Go to Railway:** https://railway.app
2. **Project → Service → Settings**
3. **Find "Source" section**
4. **Click:** "Connect GitHub Repo" or "Change Source"
5. **Select:** Your GitHub repository
6. **Railway will auto-deploy!**
7. **Wait 2-3 minutes**
8. **Check logs** for CORS messages

---

### Scenario 3: Everything Connected, But Still CORS Error

**Action:** Force Redeploy

1. **Railway → Service → Deployments**
2. **Click "..." on latest deployment**
3. **Click "Redeploy"**
4. **OR:**
   - Railway → Service → Settings → Source
   - Click "Redeploy" or "Deploy Latest Commit"
5. **Wait 2-3 minutes**
6. **Check logs** for:
   ```
   ✅ CORS regex pattern: https://.*\.vercel\.app
   🔒 CORS Middleware configured
   ```

---

### Scenario 4: Can't Use GitHub (Alternative)

**Action:** Set Environment Variable (Temporary)

1. **Railway → Service → Variables**
2. **Add:**
   - Name: `FRONTEND_URL`
   - Value: `https://projrcts-kpe1lttor-raghavagama-5013s-projects.vercel.app`
3. **Save** - Railway redeploys
4. **Wait 2-3 minutes**

**Note:** This only works for THIS specific Vercel URL. If Vercel changes the URL, you'll need to update it again.

---

## After Fix: Verify It Works

1. **Check Railway Logs:**
   - Should see: `✅ CORS regex pattern: https://.*\.vercel\.app`

2. **Test Your App:**
   - Go to Vercel app
   - Upload a resume
   - Should work! ✅

---

## Most Common Issue

**Railway is NOT connected to GitHub**, so it can't get the latest code.

**Solution:** Connect Railway to GitHub (Scenario 2)

---

## Need Help?

Tell me which scenario matches your situation, and I'll help you with the specific steps!

