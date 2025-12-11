# Vercel Setup: Add Railway URL

## ✅ You Found Your Railway URL!

Now add it to Vercel so your frontend can connect to the backend.

---

## 🎯 Step-by-Step: Add Environment Variable in Vercel

### Step 1: Go to Vercel Dashboard
1. Go to: https://vercel.com
2. Sign in if needed

### Step 2: Select Your Project
1. Click on your **frontend project** (the React/Vite app)

### Step 3: Go to Settings
1. Click **"Settings"** tab at the top
2. You'll see different sections

### Step 4: Go to Environment Variables
1. In Settings, look for **"Environment Variables"** section
2. Click on it
3. You'll see a list of variables (might be empty)

### Step 5: Add New Variable
1. Click **"Add New"** or **"Add"** button
2. Fill in:
   - **Key**: `VITE_API_URL`
   - **Value**: `https://your-railway-url.up.railway.app` (paste your Railway URL here)
   - **Environment**: Select **Production** (and Preview/Development if you want)
3. Click **"Save"**

### Step 6: IMPORTANT - Redeploy!
1. After saving, go to **"Deployments"** tab
2. Find the latest deployment
3. Click the **three dots (⋯)** menu
4. Click **"Redeploy"**
5. Wait for redeploy to complete

---

## 📋 Example Configuration

**In Vercel Environment Variables:**

```
Key: VITE_API_URL
Value: https://web-production-abc123.up.railway.app
Environment: Production
```

**Important:**
- ✅ No trailing slash at the end
- ✅ Use `https://` (not `http://`)
- ✅ Copy the exact URL from Railway

---

## ✅ Verify It's Set

### Method 1: Check in Vercel
1. Go to Settings → Environment Variables
2. You should see `VITE_API_URL` listed
3. Value should be your Railway URL

### Method 2: Test in Browser
1. After redeploy, open your Vercel app
2. Press `F12` → Console tab
3. Type: `console.log(import.meta.env.VITE_API_URL)`
4. Should show your Railway URL
5. If it shows `undefined`, the variable isn't set correctly

---

## 🔧 Complete Checklist

- [ ] Railway URL copied
- [ ] Vercel project selected
- [ ] Settings → Environment Variables opened
- [ ] Added `VITE_API_URL` with Railway URL
- [ ] Selected "Production" environment
- [ ] Saved the variable
- [ ] Redeployed Vercel project
- [ ] Tested in browser console

---

## 🎯 Quick Summary

1. **Vercel** → Your Project → **Settings**
2. **Environment Variables** → **Add New**
3. **Key**: `VITE_API_URL`
4. **Value**: Your Railway URL (no trailing slash)
5. **Environment**: Production
6. **Save** → **Redeploy**

---

## 🚨 Common Mistakes

❌ **Wrong:**
- `VITE_API_URL = https://railway.app/...` (wrong domain)
- `VITE_API_URL = http://localhost:8000` (local URL)
- `VITE_API_URL = https://your-url.up.railway.app/` (trailing slash)

✅ **Correct:**
- `VITE_API_URL = https://your-url.up.railway.app` (no trailing slash)

---

## 🧪 Test After Setup

1. **Open your Vercel app**
2. **Open browser console** (`F12`)
3. **Check API URL**: Should show your Railway URL
4. **Upload a resume file**
5. **Check Network tab**: Should see request to your Railway URL
6. **Should work!** ✅

---

**After adding the variable and redeploying, your frontend will connect to your backend!** 🎉

