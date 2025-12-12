# Verify Vercel Environment Variable is Set Correctly

## Step 1: Check if Variable Exists in Vercel

1. Go to: https://vercel.com
2. Click your project: **projrcts**
3. Go to: **Settings** → **Environment Variables**
4. Look for: `VITE_API_URL`

**Question:** Do you see `VITE_API_URL` listed?
- ✅ **YES** → Go to Step 2
- ❌ **NO** → You need to add it (see FIX_VERCEL_ENV_VAR.md)

---

## Step 2: Verify Variable Details

If you see `VITE_API_URL`, check:

### A. Variable Name
- Must be exactly: `VITE_API_URL`
- ❌ NOT: `VITE_API_URL_` (extra underscore)
- ❌ NOT: `API_URL` (missing VITE_)
- ❌ NOT: `vite_api_url` (wrong case)
- ✅ Correct: `VITE_API_URL`

### B. Variable Value
- Should be: `https://projrcts-production.up.railway.app`
- ❌ NOT: `https://projrcts-production.up.railway.app/` (trailing slash)
- ❌ NOT: `http://projrcts-production.up.railway.app` (http instead of https)
- ✅ Correct: `https://projrcts-production.up.railway.app`

### C. Environment Checkboxes
- Must have at least: ☑ **Production** checked
- Should also have: ☑ Preview, ☑ Development (optional but recommended)

---

## Step 3: Check if You Redeployed

**Critical:** After adding/updating the variable, you MUST redeploy!

### Check Deployment Time:
1. Go to: **Deployments** tab
2. Look at the latest deployment
3. **Question:** Was it deployed AFTER you added the variable?
   - ✅ **YES** (deployed after adding variable) → Go to Step 4
   - ❌ **NO** (deployed before adding variable) → You need to redeploy!

### How to Redeploy:
1. Go to **Deployments** tab
2. Click **"..."** (three dots) on the latest deployment
3. Click **"Redeploy"**
4. Wait 1-2 minutes

---

## Step 4: Verify in Browser Console

After redeploying, test your app:

1. Open your Vercel app URL
2. Open browser console (F12 → Console tab)
3. Try uploading a file
4. Look for this log:
   ```
   🔍 Debug Info:
     API_URL from config: https://projrcts-production.up.railway.app
   ```

**What you see:**
- ✅ **Correct URL** (`https://projrcts-production.up.railway.app`) → Variable is set correctly!
- ❌ **localhost** (`http://localhost:8000`) → Variable is NOT set or not redeployed

---

## Step 5: Clear Browser Cache (If Still Not Working)

Sometimes browsers cache old JavaScript:

1. **Hard Refresh:**
   - Windows: `Ctrl + Shift + R` or `Ctrl + F5`
   - Or: Open DevTools (F12) → Right-click refresh button → "Empty Cache and Hard Reload"

2. **Or Clear Cache:**
   - Chrome: Settings → Privacy → Clear browsing data → Cached images and files
   - Clear cache for last hour

3. **Try Again:**
   - Reload your Vercel app
   - Check console again

---

## Common Issues and Fixes

### Issue 1: Variable Name Wrong
**Symptom:** Still shows localhost in console
**Fix:** 
- Delete the variable
- Add it again with exact name: `VITE_API_URL`
- Redeploy

### Issue 2: Not Redeployed
**Symptom:** Variable exists but console still shows localhost
**Fix:**
- Go to Deployments → Redeploy latest
- Wait 2-3 minutes
- Try again

### Issue 3: Wrong Environment
**Symptom:** Works in one environment but not another
**Fix:**
- Make sure variable is enabled for Production
- Check all three checkboxes (Production, Preview, Development)

### Issue 4: Browser Cache
**Symptom:** Variable set, redeployed, but still shows old value
**Fix:**
- Hard refresh (Ctrl + Shift + R)
- Or clear browser cache
- Or try incognito/private window

---

## Quick Checklist

- [ ] Variable name: `VITE_API_URL` (exact spelling)
- [ ] Variable value: `https://projrcts-production.up.railway.app` (no trailing slash)
- [ ] Enabled for Production environment
- [ ] Redeployed after adding/updating variable
- [ ] Browser console shows correct API_URL (not localhost)
- [ ] Cleared browser cache if needed

---

## Still Not Working?

If you've checked everything and it's still not working:

1. **Double-check variable name:** Must be exactly `VITE_API_URL`
2. **Delete and re-add:** Sometimes helps
3. **Check Vercel build logs:**
   - Deployments → Latest deployment → Build Logs
   - Look for any errors
4. **Try a different browser:** To rule out cache issues
5. **Check if variable is in build:**
   - Vercel should show environment variables in build logs
   - Look for `VITE_API_URL` in the build output

---

## Need Help?

Tell me:
1. Do you see `VITE_API_URL` in Vercel Environment Variables?
2. What is the exact value you set?
3. Did you redeploy after setting it?
4. What does the browser console show for API_URL?

