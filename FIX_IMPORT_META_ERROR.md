# Fix: "Cannot use 'import.meta' outside a module"

## Problem
The error happens when trying to use `import.meta.env` in the browser console.

## Solution

### ✅ Correct Way to Check API URL

**Don't use `import.meta.env` in browser console!**

Instead, I've added a way to check it:

1. **Open your Vercel app**
2. **Press `F12`** → **Console** tab
3. **Type:**
   ```javascript
   console.log(window.__API_URL__);
   ```
4. **Or check the debug logs:**
   - Upload a file
   - Look at console logs
   - You'll see: `API_URL from config: [your-url]`

---

## 🔍 How to Check if Environment Variable is Set

### Method 1: Check Console Logs

1. **Open your Vercel app**
2. **Press `F12`** → **Console** tab
3. **Try uploading a file**
4. **Look for this log:**
   ```
   🔍 Debug Info:
     API_URL from config: https://your-railway-url.up.railway.app
   ```

**What it shows:**
- ✅ Shows Railway URL → Variable is set correctly
- ❌ Shows `http://localhost:8000` → Variable NOT set

### Method 2: Check Network Tab

1. **Open DevTools** (`F12`)
2. **Click "Network" tab**
3. **Try uploading a file**
4. **Find the request** to `/analyze-bulk`
5. **Check the Request URL:**
   - Should be: `https://your-railway-url.up.railway.app/analyze-bulk`
   - If it's `http://localhost:8000/analyze-bulk` → Variable not set

---

## 🔧 Fix: Set Environment Variable in Vercel

### If API_URL shows `http://localhost:8000`:

1. **Go to Vercel Dashboard**
2. **Your Project** → **Settings** → **Environment Variables**
3. **Add:**
   - **Key**: `VITE_API_URL`
   - **Value**: `https://your-railway-url.up.railway.app` (your Railway URL)
   - **Environment**: Production
4. **Save**
5. **Go to Deployments** → **Redeploy** latest deployment
6. **Wait for redeploy to complete**

---

## ✅ Verify It's Fixed

After redeploying:

1. **Open your Vercel app**
2. **Open Console** (`F12`)
3. **Try uploading a file**
4. **Check the log:**
   ```
   🔍 Debug Info:
     API_URL from config: https://your-railway-url.up.railway.app
   ```

If it shows your Railway URL, it's fixed! ✅

---

## 🐛 Still Getting Network Error?

### Check These:

1. **Is API_URL correct?**
   - Check console logs
   - Should show your Railway URL

2. **Does Railway URL work?**
   - Visit: `https://your-railway-url.up.railway.app`
   - Should see: `{"message": "Resume Analyzer API is running"}`

3. **What's the exact error?**
   - Check browser console
   - Check Network tab
   - Share the error message

---

## 📋 Quick Checklist

- [ ] `VITE_API_URL` set in Vercel
- [ ] Value is your Railway URL (no trailing slash)
- [ ] Set for Production environment
- [ ] Vercel project redeployed after setting variable
- [ ] Console shows Railway URL (not localhost)
- [ ] Railway URL works when visited directly

---

**The `import.meta` error is just from trying to use it in console. The actual check is in the code - look at the console logs when you upload a file!** 🔍

