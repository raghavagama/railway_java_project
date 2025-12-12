# Troubleshoot: "API URL not configured" After Setting Variable

## If You've Already Set the Variable

If you've configured `VITE_API_URL` in Vercel but still get the error, check these:

---

## 1. Verify Variable Name (Most Common Issue)

**Must be exactly:** `VITE_API_URL`

Common mistakes:
- ❌ `VITE_API_URL_` (extra underscore)
- ❌ `API_URL` (missing VITE_ prefix)
- ❌ `vite_api_url` (wrong case - must be uppercase)
- ❌ `VITE-API-URL` (hyphens instead of underscores)
- ✅ `VITE_API_URL` (correct!)

**Fix:** Delete the variable and add it again with exact name.

---

## 2. Check if You Redeployed

**Critical:** Environment variables only work in NEW deployments!

### How to Check:
1. Vercel → Deployments tab
2. Look at the timestamp of latest deployment
3. **Question:** Was it deployed AFTER you added the variable?
   - If NO → You need to redeploy!

### How to Redeploy:
1. Deployments tab
2. Click "..." on latest deployment
3. Click "Redeploy"
4. Wait 1-2 minutes

---

## 3. Verify Variable Value

**Should be:** `https://projrcts-production.up.railway.app`

Common mistakes:
- ❌ `https://projrcts-production.up.railway.app/` (trailing slash)
- ❌ `http://projrcts-production.up.railway.app` (http instead of https)
- ❌ `projrcts-production.up.railway.app` (missing https://)
- ✅ `https://projrcts-production.up.railway.app` (correct!)

---

## 4. Check Environment Checkboxes

When adding the variable, make sure:
- ☑ **Production** is checked (required!)
- ☑ Preview (recommended)
- ☑ Development (optional)

If Production is not checked, it won't work in production!

---

## 5. Clear Browser Cache

Sometimes the browser shows old cached JavaScript:

1. **Hard Refresh:**
   - Press: `Ctrl + Shift + R` (Windows)
   - Or: `Ctrl + F5`
   - Or: Open DevTools (F12) → Right-click refresh → "Empty Cache and Hard Reload"

2. **Or try Incognito:**
   - Open incognito/private window
   - Visit your Vercel app
   - Test again

---

## 6. Check Browser Console

After redeploying, check what the console shows:

1. Open your Vercel app
2. Press F12 → Console tab
3. Try uploading a file
4. Look for: `API_URL from config: ...`

**What you should see:**
```
🔍 Debug Info:
  API_URL from config: https://projrcts-production.up.railway.app
```

**If you see:**
```
API_URL from config: http://localhost:8000
```
→ The variable is NOT being picked up!

---

## 7. Verify in Vercel Build Logs

Check if Vercel is using the variable:

1. Vercel → Deployments → Latest deployment
2. Click on the deployment
3. Check "Build Logs"
4. Look for environment variables being used
5. Should see `VITE_API_URL` in the build

---

## Step-by-Step Fix

### If Variable Doesn't Exist:
1. Vercel → Settings → Environment Variables
2. Add: `VITE_API_URL` = `https://projrcts-production.up.railway.app`
3. Check Production, Preview, Development
4. Save
5. **Redeploy** (Deployments → ... → Redeploy)

### If Variable Exists But Not Working:
1. **Delete** the variable
2. **Add it again** with exact name: `VITE_API_URL`
3. **Verify value:** `https://projrcts-production.up.railway.app`
4. **Check Production** checkbox
5. **Save**
6. **Redeploy** (Deployments → ... → Redeploy)
7. **Wait 2-3 minutes**
8. **Hard refresh** browser (Ctrl + Shift + R)
9. **Test again**

---

## Quick Test

After fixing, test:

1. Open Vercel app
2. Open browser console (F12)
3. Type: `window.__API_URL__` (if in dev mode)
4. Or: Upload a file and check console logs
5. Should see: `https://projrcts-production.up.railway.app`

---

## Still Not Working?

If you've tried everything:

1. **Screenshot** your Vercel Environment Variables page
2. **Check** the exact variable name and value
3. **Verify** you redeployed after setting it
4. **Check** browser console for what API_URL it's using
5. **Try** a different browser or incognito mode

Tell me what you find and I'll help debug further!

