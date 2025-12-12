# Quick Fix: Set Environment Variable in Railway

## Step-by-Step Instructions

### Step 1: Open Railway Dashboard
1. Go to: https://railway.app
2. Log in to your account
3. You should see your project: **adventurous-victory**

### Step 2: Open Your Service
1. Click on the project **adventurous-victory**
2. You'll see a service (usually shows "Python" or "FastAPI")
3. **Click on the service** (not the project settings)

### Step 3: Go to Variables Tab
1. Look for tabs at the top: **Deployments**, **Metrics**, **Logs**, **Settings**, **Variables**
2. Click on **"Variables"** tab
   - OR go to **Settings** → Scroll down to **"Variables"** section

### Step 4: Add Environment Variable
1. Click **"New Variable"** or **"Add Variable"** button
2. Fill in:
   - **Variable Name:** `FRONTEND_URL`
   - **Value:** `https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app`
3. Click **"Add"** or **"Save"**

### Step 5: Wait for Redeploy
1. Railway will automatically detect the new variable
2. It will trigger a redeploy (you'll see a new deployment starting)
3. Wait **2-3 minutes** for deployment to complete
4. Check the **"Deployments"** tab to see the status

### Step 6: Verify It Works
1. Go to **"Logs"** tab
2. Look for these messages:
   - `✅ Frontend URL configured: https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app`
   - `✅ CORS regex pattern: https://.*\.vercel\.app`
3. Test your Vercel app - try uploading a resume

## Alternative: If Variables Tab is Not Visible

If you can't find the Variables tab:

1. Go to **Settings** tab
2. Look for **"Environment Variables"** section
3. Add the variable there

## What This Does

- The `FRONTEND_URL` variable tells the backend which frontend domain to allow
- The CORS regex `https://.*\.vercel\.app` should already allow all Vercel domains
- Setting this variable ensures your specific Vercel URL is explicitly allowed
- Railway will redeploy automatically with the new configuration

## Still Having Issues?

1. **Check Railway Logs:**
   - Go to **Logs** tab
   - Look for errors or CORS-related messages
   - Make sure the service is running (green status)

2. **Verify the URL:**
   - Make sure the Vercel URL is correct
   - It should match exactly what you see in your browser

3. **Check Deployment Status:**
   - Go to **Deployments** tab
   - Make sure the latest deployment is **"Active"** (green checkmark)

