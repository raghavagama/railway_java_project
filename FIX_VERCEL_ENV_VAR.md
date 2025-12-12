# Fix: "API URL not configured" Error

## The Error
```
API URL not configured. Please check environment variables.
```

## What This Means
Your Vercel frontend doesn't have the `VITE_API_URL` environment variable set, so it's defaulting to `http://localhost:8000` (which doesn't work in production).

## The Fix: Set Environment Variable in Vercel

### Step 1: Go to Vercel Dashboard
1. Open: https://vercel.com
2. Log in
3. Click on your project: **projrcts**

### Step 2: Open Environment Variables
1. Click **"Settings"** tab (at the top)
2. In the left sidebar, click **"Environment Variables"**

### Step 3: Add the Variable
1. Click **"Add New"** button
2. Fill in:
   - **Key:** `VITE_API_URL`
   - **Value:** `https://projrcts-production.up.railway.app`
   - **Environment:** Check all three:
     - ☑ Production
     - ☑ Preview
     - ☑ Development
3. Click **"Save"**

### Step 4: Redeploy (IMPORTANT!)
After adding the variable, you MUST redeploy:

**Option A: Automatic**
- Vercel might show a popup asking to redeploy
- Click **"Redeploy"**

**Option B: Manual**
1. Go to **"Deployments"** tab
2. Find the latest deployment
3. Click the **"..."** (three dots) menu
4. Click **"Redeploy"**
5. Wait 1-2 minutes for deployment to complete

### Step 5: Verify It's Working
1. After redeploy, open your Vercel app
2. Open browser console (F12 → Console tab)
3. Try uploading a file
4. You should see:
   ```
   🔍 Debug Info:
     API_URL from config: https://projrcts-production.up.railway.app
   ```
5. If you see `http://localhost:8000` instead, the variable is not set correctly

## Important Notes

- **Variable name must be:** `VITE_API_URL` (exact spelling, case-sensitive)
- **Must start with `VITE_`** - Vite only exposes variables that start with `VITE_`
- **Value should be:** Your Railway backend URL (no trailing slash)
- **You MUST redeploy** after adding/updating environment variables
- **Old deployments don't have the variable** - only new deployments after you add it

## Quick Checklist

- [ ] Variable name: `VITE_API_URL` (exact)
- [ ] Variable value: `https://projrcts-production.up.railway.app`
- [ ] Enabled for Production environment
- [ ] Redeployed after adding variable
- [ ] Browser console shows correct API_URL (not localhost)

## After Fixing This

Once you set `VITE_API_URL` in Vercel and redeploy:
1. ✅ Frontend will know where to find the backend
2. ❌ You'll still get CORS error (until Railway deploys latest code)
3. ✅ But at least the frontend will try to connect to the right place

## Next Steps

After fixing the Vercel environment variable:
1. Set `VITE_API_URL` in Vercel ✅ (this fixes "API URL not configured")
2. Deploy latest code to Railway (this fixes CORS error)

Both need to be fixed for the app to work!

