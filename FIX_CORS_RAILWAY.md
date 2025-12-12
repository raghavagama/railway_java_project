# Fix CORS Error in Railway

## Problem
You're getting a CORS error because Railway hasn't deployed the latest backend code with the CORS fix.

## Solution Options

### Option 1: Update Code in Railway (Easiest if you have GitHub connected)

1. **Push your code to GitHub:**
   - If you have GitHub Desktop or Git installed, commit and push the changes
   - The files are already restored locally

2. **Railway will auto-deploy:**
   - Railway should automatically detect the push and redeploy
   - Wait 2-3 minutes for deployment to complete

### Option 2: Manual Update in Railway (If no Git)

1. **Go to Railway Dashboard:**
   - Open https://railway.app
   - Click on your project: `adventurous-victory`

2. **Open the Service:**
   - Click on the service (usually named after your project)

3. **Go to Settings:**
   - Click "Settings" tab

4. **Find "Source" section:**
   - Look for "Connect GitHub Repo" or "Deploy from GitHub"
   - If not connected, connect your GitHub repo
   - If connected, click "Redeploy" or "Deploy Latest Commit"

### Option 3: Set Environment Variable (Quick Fix)

1. **Go to Railway Dashboard:**
   - Open https://railway.app
   - Click on your project

2. **Go to Variables:**
   - Click "Variables" tab
   - Or go to Service → Settings → Variables

3. **Add Environment Variable:**
   - Click "New Variable"
   - Name: `FRONTEND_URL`
   - Value: `https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app`
   - Click "Add"

4. **Redeploy:**
   - Go to "Deployments" tab
   - Click "Redeploy" on the latest deployment
   - Or Railway will auto-redeploy when you add the variable

### Option 4: Use Railway CLI (Advanced)

If you have Railway CLI installed:

```bash
railway login
railway link
railway up
```

## Verify the Fix

1. **Check Railway Logs:**
   - Go to Railway → Your Service → Logs
   - Look for: `✅ CORS regex pattern: https://.*\.vercel\.app`
   - Look for: `✅ CORS origins configured: [...]`

2. **Test the API:**
   - Open: `https://projrcts-production.up.railway.app/`
   - Should see: `{"message":"Resume Analyzer API is running"}`

3. **Test from Frontend:**
   - Go to your Vercel app
   - Try uploading a resume
   - Should work without CORS error

## Important Notes

- The CORS regex `https://.*\.vercel\.app` should match ALL Vercel domains automatically
- You don't need to set `FRONTEND_URL` if the regex is working
- The 405 error might also indicate the endpoint isn't deployed - check Railway logs
- After redeploying, wait 1-2 minutes for the service to fully start

## If Still Not Working

1. Check Railway logs for errors
2. Verify the service is running (green status)
3. Make sure the endpoint `/analyze-bulk` exists in the logs
4. Try accessing `https://projrcts-production.up.railway.app/docs` to see the API documentation

