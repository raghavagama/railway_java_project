# Vercel Environment Variables Setup

## What You Need to Set in Vercel

Your frontend needs to know where your backend API is located. Set this environment variable:

**Variable Name:** `VITE_API_URL`  
**Value:** `https://projrcts-production.up.railway.app`

## Step-by-Step Instructions

### Step 1: Go to Vercel Dashboard
1. Open: https://vercel.com
2. Log in to your account
3. Find your project: **projrcts** (or whatever you named it)

### Step 2: Open Project Settings
1. Click on your project
2. Click on **"Settings"** tab (at the top)
3. In the left sidebar, click **"Environment Variables"**

### Step 3: Add Environment Variable
1. Click **"Add New"** or **"Add Environment Variable"** button
2. Fill in:
   - **Key:** `VITE_API_URL`
   - **Value:** `https://projrcts-production.up.railway.app`
   - **Environment:** Select **Production**, **Preview**, and **Development** (or just **Production** if you only want it for production)
3. Click **"Save"**

### Step 4: Redeploy Your App
1. After saving, Vercel will ask if you want to redeploy
2. Click **"Redeploy"** or go to **"Deployments"** tab
3. Click the **"..."** (three dots) on the latest deployment
4. Click **"Redeploy"**
5. Wait 1-2 minutes for deployment to complete

### Step 5: Verify It's Working
1. After redeploy, open your Vercel app URL
2. Open browser console (F12)
3. You should see in the logs:
   - `API_URL from config: https://projrcts-production.up.railway.app`
4. Try uploading a resume - it should work!

## Important Notes

- **VITE_** prefix is required! Vite only exposes environment variables that start with `VITE_`
- The value should be your Railway backend URL (no trailing slash)
- After adding the variable, you MUST redeploy for it to take effect
- The variable is used in `src/config.ts` to set the API URL

## Troubleshooting

### If the variable doesn't work:
1. Make sure it's named exactly: `VITE_API_URL` (case-sensitive)
2. Make sure you redeployed after adding it
3. Check the browser console - it should log the API_URL
4. Verify the Railway URL is correct and accessible

### Check if variable is set:
1. Go to Vercel → Your Project → Settings → Environment Variables
2. You should see `VITE_API_URL` listed there
3. Make sure it's enabled for the environment you're using (Production/Preview)

