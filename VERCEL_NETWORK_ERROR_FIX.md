# Fix Network Error in Vercel - Step by Step

## 🔴 Problem
Getting "Network Error" when using the app on `project.vercel.app`

## ✅ Solution Steps

### Step 1: Set Environment Variable in Vercel (MOST IMPORTANT!)

1. Go to https://vercel.com
2. Click your **project**
3. Go to **Settings** → **Environment Variables**
4. Click **"Add New"**
5. Add:
   - **Key**: `VITE_API_URL`
   - **Value**: `https://your-backend.railway.app` (your actual Railway URL)
   - **Environment**: Select **Production** (and Preview/Development if you want)
6. Click **"Save"**
7. **IMPORTANT**: Go to **Deployments** tab
8. Click the **three dots** (⋯) on latest deployment
9. Click **"Redeploy"**
10. Wait for redeploy to complete

### Step 2: Verify Backend is Running

1. Visit: `https://your-backend.railway.app`
2. Should see: `{"message": "Resume Analyzer API is running"}`
3. If not, check Railway dashboard

### Step 3: Test in Browser Console

1. Open your Vercel app: `https://your-app.vercel.app`
2. Press `F12` → **Console** tab
3. Type:
   ```javascript
   console.log(import.meta.env.VITE_API_URL);
   ```
4. Should show your Railway backend URL
5. If it shows `undefined` or `http://localhost:8000`, the env var isn't set!

### Step 4: Check Network Tab

1. Open DevTools (`F12`)
2. Click **Network** tab
3. Try uploading a file
4. Look for request to `/analyze-bulk`
5. Check:
   - **Status**: Should be 200 (not CORS error)
   - **Request URL**: Should be your Railway URL
   - **Error**: If any, note the message

---

## 🔧 Common Issues & Fixes

### Issue 1: Environment Variable Not Set

**Symptom**: Console shows `undefined` or `http://localhost:8000`

**Fix**:
1. Go to Vercel → Settings → Environment Variables
2. Add `VITE_API_URL` with your Railway URL
3. **Redeploy** (important!)

### Issue 2: CORS Error

**Symptom**: Browser console shows CORS error

**Fix**: 
- I've updated the code to allow all Vercel domains
- Make sure you commit and push the updated `main.py`
- Railway will auto-redeploy

### Issue 3: Backend Not Accessible

**Symptom**: Can't reach `https://your-backend.railway.app`

**Fix**:
1. Check Railway dashboard
2. Make sure service is running
3. Check if URL is correct

### Issue 4: Wrong Backend URL

**Symptom**: 404 errors

**Fix**:
1. Get correct Railway URL from Railway dashboard
2. Update `VITE_API_URL` in Vercel
3. Redeploy

---

## ✅ Quick Checklist

- [ ] `VITE_API_URL` set in Vercel environment variables
- [ ] Value is correct Railway backend URL (no trailing slash)
- [ ] Set for **Production** environment
- [ ] Vercel project **redeployed** after adding variable
- [ ] Backend is running and accessible
- [ ] CORS updated in backend code
- [ ] Backend code committed and pushed
- [ ] Railway auto-redeployed backend

---

## 🧪 Test After Fix

1. **Open your Vercel app**
2. **Open browser console** (`F12`)
3. **Check API URL**: Should show Railway URL
4. **Upload a test file**
5. **Check Network tab**: Should see successful request
6. **See results**: Should display in the table

---

## 📝 Example Configuration

### Vercel Environment Variable:
```
Key: VITE_API_URL
Value: https://resume-analyzer-api.railway.app
Environment: Production
```

### Railway Environment Variable (optional):
```
Key: FRONTEND_URL
Value: https://your-app.vercel.app
```

---

## 🚨 Most Common Cause

**90% of the time**, the issue is:
- ❌ `VITE_API_URL` not set in Vercel
- ❌ Not redeployed after setting the variable

**Fix**: Set the variable AND redeploy!

---

## Still Not Working?

1. **Check browser console** for specific error message
2. **Check Network tab** for failed request details
3. **Verify Railway URL** is correct and accessible
4. **Test backend directly** via Swagger UI
5. **Check Railway logs** for any errors

The updated CORS configuration should now allow all Vercel domains! 🎉

