# Railway Environment Variable Setup - Visual Guide

## Quick Reference

**What to set:**
- **Variable Name:** `FRONTEND_URL`
- **Value:** `https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app`

## Where to Find It in Railway

### Option A: Variables Tab (Easiest)
1. Railway Dashboard → Your Project
2. Click on **Service** (the box showing your app)
3. Click **"Variables"** tab at the top
4. Click **"New Variable"**
5. Add: `FRONTEND_URL` = `https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app`

### Option B: Settings → Variables
1. Railway Dashboard → Your Project
2. Click on **Service**
3. Click **"Settings"** tab
4. Scroll to **"Variables"** section
5. Click **"New Variable"**
6. Add the variable

### Option C: Project Settings (If service-level doesn't work)
1. Railway Dashboard → Your Project
2. Click **"Settings"** (project-level, not service-level)
3. Look for **"Variables"** or **"Environment Variables"**
4. Add the variable there

## After Adding Variable

1. Railway will show: **"Redeploying..."** or a new deployment will start
2. Wait 2-3 minutes
3. Check **"Logs"** tab to see if it's working
4. Test your Vercel app

## What You Should See in Logs

After redeploy, in Railway Logs you should see:
```
✅ Frontend URL configured: https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app
✅ CORS regex pattern: https://.*\.vercel\.app
✅ CORS origins configured: ['http://localhost:5173', 'http://127.0.0.1:5173', 'https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app']
```

