# Check and Fix Vercel Environment Variables

## Problem
Your Vercel app needs the `VITE_API_URL` environment variable to know where your Railway backend is.

## How to Check if It's Set

### Step 1: Go to Vercel Dashboard
1. Open: https://vercel.com
2. Log in
3. Click on your project: **projrcts**

### Step 2: Check Environment Variables
1. Click **"Settings"** tab (at the top)
2. Click **"Environment Variables"** in the left sidebar
3. Look for: `VITE_API_URL`
   - ✅ **If you see it:** It's set! But you need to redeploy (see below)
   - ❌ **If you DON'T see it:** You need to add it (see below)

## If Variable is Missing: Add It

### Step 1: Add the Variable
1. In **Environment Variables** page, click **"Add New"**
2. Fill in:
   - **Key:** `VITE_API_URL`
   - **Value:** `https://projrcts-production.up.railway.app`
   - **Environment:** Check all three:
     - ☑ Production
     - ☑ Preview  
     - ☑ Development
3. Click **"Save"**

### Step 2: Redeploy (IMPORTANT!)
After adding/updating the variable, you MUST redeploy:

**Option A: Automatic Redeploy**
- Vercel might show a popup asking to redeploy
- Click **"Redeploy"**

**Option B: Manual Redeploy**
1. Go to **"Deployments"** tab
2. Find the latest deployment
3. Click the **"..."** (three dots) menu
4. Click **"Redeploy"**
5. Wait 1-2 minutes

## If Variable Exists But Not Working

### Check These:
1. **Is it named correctly?**
   - Must be exactly: `VITE_API_URL` (case-sensitive)
   - Must start with `VITE_` (Vite requirement)

2. **Is the value correct?**
   - Should be: `https://projrcts-production.up.railway.app`
   - No trailing slash
   - Must be your actual Railway URL

3. **Did you redeploy after adding it?**
   - Environment variables only work after redeploy
   - Old deployments don't have the new variable

4. **Is it enabled for the right environment?**
   - Make sure it's enabled for **Production**
   - Check the checkboxes when adding

## Verify It's Working

### After Redeploy:
1. Open your Vercel app URL
2. Open browser console (F12 → Console tab)
3. Try uploading a file
4. Look for this log:
   ```
   🔍 Debug Info:
     API_URL from config: https://projrcts-production.up.railway.app
   ```
5. If you see `http://localhost:8000` instead, the variable is NOT set correctly

## Quick Checklist

- [ ] Variable name: `VITE_API_URL` (exact spelling)
- [ ] Variable value: `https://projrcts-production.up.railway.app` (your Railway URL)
- [ ] Enabled for Production environment
- [ ] Redeployed after adding/updating
- [ ] Checked browser console - shows correct API_URL

## Still Not Working?

1. **Clear browser cache** and try again
2. **Check Vercel build logs:**
   - Go to Deployments → Click on latest deployment
   - Check "Build Logs" for any errors
3. **Verify Railway backend is running:**
   - Visit: `https://projrcts-production.up.railway.app/`
   - Should see: `{"message":"Resume Analyzer API is running"}`

