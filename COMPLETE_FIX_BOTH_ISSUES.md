# Complete Fix: Both Issues

## Current Problems

1. ❌ **"API URL not configured"** - Vercel frontend doesn't have `VITE_API_URL`
2. ❌ **CORS error** - Railway backend doesn't have latest CORS code

## Fix Both Issues

### Issue 1: Fix Vercel Environment Variable (5 minutes)

**Problem:** Frontend doesn't know where backend is

**Solution:**
1. Vercel → Project → Settings → Environment Variables
2. Add: `VITE_API_URL` = `https://projrcts-production.up.railway.app`
3. Enable for: Production, Preview, Development
4. Save
5. **Redeploy** (Deployments → ... → Redeploy)

**See:** `FIX_VERCEL_ENV_VAR.md` for detailed steps

---

### Issue 2: Fix Railway CORS (20 minutes)

**Problem:** Railway is running old code without CORS

**Solution:**
1. Push code to GitHub (if not already)
2. Connect Railway to GitHub
3. Railway auto-deploys latest code
4. Check Railway logs for CORS messages

**See:** `SIMPLE_GITHUB_SETUP.md` for detailed steps

---

## Order of Operations

### Step 1: Fix Vercel First (Quick - 5 min)
- Set `VITE_API_URL` in Vercel
- Redeploy Vercel app
- This fixes "API URL not configured" error

### Step 2: Fix Railway (Longer - 20 min)
- Push code to GitHub
- Connect Railway to GitHub
- Railway deploys latest code
- This fixes CORS error

---

## After Both Fixes

1. ✅ Frontend knows backend URL (Vercel env var set)
2. ✅ Backend allows frontend requests (Railway CORS configured)
3. ✅ App should work! Upload a resume and it should work

---

## Quick Status Check

### Vercel Status:
- [ ] `VITE_API_URL` environment variable set?
- [ ] Vercel app redeployed after setting variable?
- [ ] Browser console shows correct API_URL?

### Railway Status:
- [ ] Code pushed to GitHub?
- [ ] Railway connected to GitHub?
- [ ] Railway logs show CORS messages?

---

## If You Only Fix One

- **Only fix Vercel:** Frontend will try to connect, but CORS will block it
- **Only fix Railway:** Frontend won't know where to connect (API URL error)

**You need to fix BOTH for the app to work!**

