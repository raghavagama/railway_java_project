# Quick Deployment Guide

## 🚀 Deploy in 5 Steps

### Step 1: Push to GitHub

```powershell
git init
git add .
git commit -m "Resume Analyzer App"
# Create repo on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/resume-analyzer.git
git push -u origin main
```

### Step 2: Deploy Backend (Railway)

1. Go to https://railway.app → Sign up
2. "New Project" → "Deploy from GitHub"
3. Select your repo
4. Railway auto-detects Python
5. **Root Directory**: `resume-analyzer-backend`
6. Get your backend URL: `https://your-app.railway.app`

### Step 3: Deploy Frontend (Vercel)

1. Go to https://vercel.com → Sign up
2. "Add New Project" → Import GitHub repo
3. Configure:
   - Framework: Vite
   - Build: `npm run build`
   - Output: `dist`
4. **Add Environment Variable**:
   - Key: `VITE_API_URL`
   - Value: `https://your-app.railway.app` (from Step 2)
5. Deploy!

### Step 4: Update Backend CORS

In Railway dashboard, add environment variable:
- Key: `FRONTEND_URL`
- Value: `https://your-frontend.vercel.app`

Or update `app/main.py` manually with your frontend URL.

### Step 5: Test!

- Frontend: `https://your-app.vercel.app`
- Backend: `https://your-app.railway.app`
- API Docs: `https://your-app.railway.app/docs`

---

## ✅ That's It!

Your app is now live and accessible to everyone! 🎉

Share the frontend URL with anyone to use your Resume Analyzer.

