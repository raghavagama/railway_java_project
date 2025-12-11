# How to Get Your Railway Backend URL

## 🚀 Step-by-Step Guide

### Method 1: Railway Dashboard (Easiest)

1. **Go to Railway Dashboard:**
   - Visit: https://railway.app
   - Sign in if needed

2. **Select Your Project:**
   - Click on your **backend project** (the one with FastAPI/Python)

3. **Find the URL:**
   - Look at the top of the page
   - You'll see a section with your service name
   - Click on the service (or look for "Settings" tab)

4. **Get the Domain:**
   - Go to **"Settings"** tab
   - Scroll down to **"Domains"** section
   - You'll see your Railway URL like:
     - `https://your-project-name.up.railway.app`
     - OR
     - `https://your-custom-domain.railway.app` (if you set one)

5. **Copy the URL:**
   - Click the copy button next to the URL
   - Or manually copy it

### Method 2: From Deployment Logs

1. Go to Railway dashboard
2. Click your project
3. Click **"Deployments"** tab
4. Click on latest deployment
5. Look in the logs for:
   - `INFO:     Uvicorn running on http://0.0.0.0:8000`
   - The public URL is shown in Railway's interface

### Method 3: From Service Overview

1. In Railway dashboard
2. Click your backend service
3. Look at the **"Overview"** or **"Settings"** page
4. You'll see:
   - **Public Domain**: `https://your-app.up.railway.app`
   - This is your backend URL!

---

## 📋 What Your Railway URL Looks Like

Your Railway URL will be one of these formats:

```
https://your-project-name.up.railway.app
```

OR if you set a custom domain:

```
https://your-custom-domain.com
```

**Example:**
```
https://resume-analyzer-api.up.railway.app
```

---

## ✅ Verify Your URL Works

1. **Copy your Railway URL**
2. **Open in browser:**
   - Paste the URL
   - Should see: `{"message": "Resume Analyzer API is running"}`
3. **Test API docs:**
   - Add `/docs` to the URL
   - Example: `https://your-app.up.railway.app/docs`
   - Should see Swagger UI

---

## 🔧 Use This URL in Vercel

Once you have your Railway URL:

1. Go to Vercel dashboard
2. Settings → Environment Variables
3. Add:
   - **Key**: `VITE_API_URL`
   - **Value**: `https://your-app.up.railway.app` (your Railway URL)
   - **No trailing slash!**
4. Save and redeploy

---

## 🎯 Quick Checklist

- [ ] Logged into Railway
- [ ] Selected backend project
- [ ] Found URL in Settings → Domains
- [ ] Copied the URL
- [ ] Tested URL in browser (should show API message)
- [ ] Added to Vercel as `VITE_API_URL`
- [ ] Redeployed Vercel

---

## 💡 Pro Tips

1. **Railway URL format**: Always starts with `https://` and ends with `.railway.app`
2. **No port needed**: Railway handles ports automatically
3. **Test first**: Always test the URL in browser before using it
4. **Keep it secure**: Don't share your Railway URL publicly if it contains sensitive data

---

## 🆘 Can't Find It?

If you can't find your Railway URL:

1. **Check if service is deployed:**
   - Make sure your backend is actually deployed
   - Check "Deployments" tab for successful deployments

2. **Check Settings:**
   - Go to Settings → Domains
   - Railway should show your public domain

3. **Create new deployment:**
   - If no URL exists, Railway will create one on first deployment
   - Check after deployment completes

4. **Contact Railway support:**
   - If still can't find it, check Railway documentation
   - Or contact their support

---

## 📝 Example

**Your Railway URL might look like:**
```
https://resume-analyzer-backend-production.up.railway.app
```

**Use this in Vercel:**
```
VITE_API_URL = https://resume-analyzer-backend-production.up.railway.app
```

**Test it:**
- Visit: `https://resume-analyzer-backend-production.up.railway.app`
- Should see: `{"message": "Resume Analyzer API is running"}`

That's your backend URL! 🎉

