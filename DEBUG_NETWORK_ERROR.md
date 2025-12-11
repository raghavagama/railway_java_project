# Debug Network Error - Step by Step

## 🔍 Immediate Checks

### Check 1: Environment Variable in Browser

1. **Open your Vercel app**
2. **Press `F12`** → **Console** tab
3. **Type this and press Enter:**
   ```javascript
   console.log("API URL:", import.meta.env.VITE_API_URL);
   ```

**What does it show?**
- ✅ Shows your Railway URL → Variable is set correctly
- ❌ Shows `undefined` → Variable not set
- ❌ Shows `http://localhost:8000` → Variable not set

**If wrong, fix in Vercel:**
1. Settings → Environment Variables
2. Delete `VITE_API_URL` if exists
3. Add again with correct Railway URL
4. **Redeploy!**

---

### Check 2: Test Railway URL Directly

1. **Copy your Railway URL**
2. **Paste in browser address bar**
3. **Press Enter**

**What do you see?**
- ✅ `{"message": "Resume Analyzer API is running"}` → Backend works!
- ❌ Error or can't connect → Backend issue

**If backend doesn't work:**
- Check Railway dashboard
- Check if service is running
- Check Railway logs

---

### Check 3: Check Browser Console Error

1. **Open your Vercel app**
2. **Press `F12`** → **Console** tab
3. **Try uploading a file**
4. **Look for error messages**

**Common errors:**
- `CORS policy: No 'Access-Control-Allow-Origin'` → CORS issue
- `Failed to fetch` → Can't reach backend
- `Network Error` → Connection problem
- `404 Not Found` → Wrong URL
- `Timeout` → Backend too slow

**Share the exact error message!**

---

### Check 4: Check Network Tab

1. **Open DevTools** (`F12`)
2. **Click "Network" tab**
3. **Try uploading a file**
4. **Find the request** (look for `/analyze-bulk`)
5. **Click on it**
6. **Check:**
   - **Status**: What status code? (200, 404, 500, etc.)
   - **Request URL**: Is it your Railway URL?
   - **Headers**: Check request/response headers
   - **Response**: What's the response?

---

## 🔧 Quick Fixes

### Fix 1: Verify Environment Variable

**In Vercel:**
- Key: `VITE_API_URL`
- Value: `https://your-railway-url.up.railway.app` (no trailing slash!)
- Environment: Production

**Then:**
- Go to Deployments
- Redeploy the latest deployment

### Fix 2: Test Backend

Visit your Railway URL:
- Should show: `{"message": "Resume Analyzer API is running"}`
- If not, backend is down

### Fix 3: Check CORS

The backend should allow Vercel domains. I've configured it with:
```python
allow_origin_regex=r"https://.*\.vercel\.app"
```

**Make sure:**
- Backend code is deployed to Railway
- Latest code with CORS fix is live

---

## 🧪 Test Commands

### Test 1: Check Environment Variable
```javascript
// In browser console on your Vercel app
console.log(import.meta.env.VITE_API_URL);
```

### Test 2: Test Backend
```bash
# Visit in browser
https://your-railway-url.up.railway.app
```

### Test 3: Test API Endpoint
```bash
# Visit in browser
https://your-railway-url.up.railway.app/docs
```

---

## 📋 What to Share

To help debug, please share:

1. **What does `import.meta.env.VITE_API_URL` show in console?**
2. **What error appears in browser console?**
3. **What status code in Network tab?**
4. **Does Railway URL work when visited directly?**
5. **What's the exact error message?**

---

## 🚀 Most Common Issues

### Issue 1: Environment Variable Not Set
**Fix**: Set `VITE_API_URL` in Vercel and redeploy

### Issue 2: Wrong URL Format
**Fix**: Make sure URL is `https://...` with no trailing slash

### Issue 3: Backend Not Running
**Fix**: Check Railway dashboard, restart service if needed

### Issue 4: CORS Error
**Fix**: Make sure backend code with CORS fix is deployed

---

**Run the checks above and share what you find!** 🔍

