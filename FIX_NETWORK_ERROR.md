# Fix Network Error in Vercel

## Problem
Getting "Network Error" when trying to use the app on Vercel.

## Common Causes

1. **CORS not configured correctly**
2. **Frontend can't reach backend**
3. **Environment variable not set**
4. **Backend URL incorrect**

---

## Solutions

### Solution 1: Check Environment Variable in Vercel

1. Go to https://vercel.com
2. Click your project
3. Go to **Settings** → **Environment Variables**
4. Check if `VITE_API_URL` is set
5. Value should be: `https://your-backend.railway.app`
6. Make sure it's set for **Production** environment
7. **Redeploy** after adding/changing variables

### Solution 2: Check Backend CORS

The backend should allow your Vercel domain. Check `app/main.py`:

```python
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

# Allow all Vercel domains
origins.extend([
    "https://*.vercel.app",  # This should allow all Vercel apps
])
```

### Solution 3: Check Backend is Running

1. Visit: `https://your-backend.railway.app`
2. Should see: `{"message": "Resume Analyzer API is running"}`
3. If not, backend might be down

### Solution 4: Check Browser Console

1. Open your Vercel app
2. Press `F12` → Console tab
3. Look for error messages:
   - CORS error?
   - Connection refused?
   - 404 Not Found?
   - Network timeout?

---

## Quick Fix Steps

### Step 1: Verify Backend URL

In Vercel Dashboard:
- Settings → Environment Variables
- `VITE_API_URL` = `https://your-backend.railway.app`
- **No trailing slash!**

### Step 2: Update CORS (if needed)

If your Vercel URL is specific, add it to Railway:
- Railway Dashboard → Variables
- Add: `FRONTEND_URL` = `https://your-app.vercel.app`

### Step 3: Redeploy

After changing environment variables:
- **Vercel**: Will auto-redeploy or trigger manual redeploy
- **Railway**: Should auto-redeploy, or restart service

### Step 4: Test

1. Open your Vercel app
2. Open browser console (`F12`)
3. Check for errors
4. Try uploading a file
5. Check Network tab for the API call

---

## Debugging Steps

### 1. Check API URL in Browser

Open browser console, type:
```javascript
console.log(import.meta.env.VITE_API_URL);
```

Should show your Railway backend URL.

### 2. Test Backend Directly

Visit: `https://your-backend.railway.app/docs`
- Should show Swagger UI
- Try uploading a file here
- If this works, backend is fine

### 3. Check Network Tab

1. Open DevTools (`F12`)
2. Network tab
3. Upload a file
4. Look for request to `/analyze-bulk`
5. Check:
   - Status code
   - Error message
   - Response

---

## Common Error Messages

### "Network Error" or "Failed to fetch"
- **Cause**: Can't reach backend
- **Fix**: Check `VITE_API_URL` is correct

### CORS Error
- **Cause**: Backend not allowing your domain
- **Fix**: Add your Vercel URL to CORS origins

### 404 Not Found
- **Cause**: Wrong backend URL
- **Fix**: Check Railway URL is correct

### Timeout
- **Cause**: Backend taking too long
- **Fix**: Check Railway logs for errors

---

## Verify Configuration

### Frontend (Vercel)
- ✅ `VITE_API_URL` environment variable set
- ✅ Value is correct Railway URL
- ✅ No trailing slash in URL
- ✅ Set for Production environment

### Backend (Railway)
- ✅ Service is running
- ✅ CORS allows `*.vercel.app`
- ✅ API endpoint `/analyze-bulk` exists
- ✅ No errors in logs

---

## Test Checklist

- [ ] Backend accessible: `https://your-backend.railway.app`
- [ ] Backend docs work: `https://your-backend.railway.app/docs`
- [ ] Vercel env var set: `VITE_API_URL`
- [ ] CORS configured correctly
- [ ] Both services redeployed
- [ ] Browser console checked for errors
- [ ] Network tab checked for request details

---

## Still Not Working?

1. **Check Railway logs** for errors
2. **Check Vercel logs** for build/runtime errors
3. **Test backend directly** via Swagger UI
4. **Check browser console** for specific error
5. **Verify URLs** are correct (no typos)

The most common issue is the `VITE_API_URL` environment variable not being set correctly in Vercel!

