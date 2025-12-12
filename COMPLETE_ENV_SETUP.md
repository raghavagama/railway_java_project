# Complete Environment Variables Setup Guide

## Summary
You need to set environment variables in **TWO places**:

1. **Vercel** (Frontend) → `VITE_API_URL`
2. **Railway** (Backend) → `FRONTEND_URL`

---

## Part 1: Vercel (Frontend) Setup

### What to Set:
- **Variable:** `VITE_API_URL`
- **Value:** `https://projrcts-production.up.railway.app`

### Steps:
1. Go to: https://vercel.com
2. Click your project: **projrcts**
3. Click **Settings** → **Environment Variables**
4. Click **"Add New"**
5. Enter:
   - Key: `VITE_API_URL`
   - Value: `https://projrcts-production.up.railway.app`
   - Environment: ☑ Production, ☑ Preview, ☑ Development
6. Click **"Save"**
7. **IMPORTANT:** Redeploy your app (Deployments → ... → Redeploy)

### Why:
- Tells your frontend where to find the backend API
- Without this, frontend defaults to `http://localhost:8000` (won't work in production)

---

## Part 2: Railway (Backend) Setup

### What to Set:
- **Variable:** `FRONTEND_URL`
- **Value:** `https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app`

### Steps:
1. Go to: https://railway.app
2. Click your project: **adventurous-victory**
3. Click on your **Service** (Python/FastAPI)
4. Click **"Variables"** tab (or Settings → Variables)
5. Click **"New Variable"**
6. Enter:
   - Key: `FRONTEND_URL`
   - Value: `https://projrcts-pk5k5xt1o-raghavagama-5013s-projects.vercel.app`
7. Click **"Add"**
8. Railway will auto-redeploy (wait 2-3 minutes)

### Why:
- Tells your backend which frontend domain to allow (CORS)
- The regex `https://.*\.vercel\.app` should also work, but this ensures your specific URL is allowed

---

## Verification Checklist

### Vercel:
- [ ] Variable `VITE_API_URL` is set
- [ ] Value is your Railway URL
- [ ] App has been redeployed after setting variable
- [ ] Browser console shows correct API_URL (not localhost)

### Railway:
- [ ] Variable `FRONTEND_URL` is set
- [ ] Value is your Vercel URL
- [ ] Service has been redeployed
- [ ] Logs show: `✅ Frontend URL configured: ...`

### Test:
- [ ] Visit Railway: `https://projrcts-production.up.railway.app/` → Should work
- [ ] Visit Vercel app → Should load
- [ ] Upload a resume → Should work without CORS error

---

## Troubleshooting

### "Network Error" or CORS Error:
1. Check Vercel: Is `VITE_API_URL` set and app redeployed?
2. Check Railway: Is `FRONTEND_URL` set and service redeployed?
3. Check Railway logs: Do you see CORS configuration messages?
4. Wait 2-3 minutes after setting variables for redeploy to complete

### "API URL not configured" Error:
- Vercel variable `VITE_API_URL` is missing or not redeployed
- Check browser console - it will show the current API_URL value

### 405 Method Not Allowed:
- Railway backend might not be running
- Check Railway logs for errors
- Verify the endpoint `/analyze-bulk` exists in Railway logs

