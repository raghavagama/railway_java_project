# Quick Guide: Find Your Railway URL

## 🎯 Fastest Way

1. **Go to**: https://railway.app
2. **Click** your backend project
3. **Click** "Settings" tab
4. **Scroll** to "Domains" section
5. **Copy** the URL shown (starts with `https://`)

**That's it!** That's your Railway backend URL.

---

## 📍 Where to Look

### Option 1: Settings → Domains
- Most reliable location
- Shows your public domain

### Option 2: Service Overview
- Top of the service page
- Shows "Public Domain"

### Option 3: Deployment Logs
- After deployment
- Shows the URL in logs

---

## ✅ Test Your URL

Copy the URL and paste in browser:
```
https://your-app.up.railway.app
```

**Should see:**
```json
{"message": "Resume Analyzer API is running"}
```

**If you see this, that's your correct URL!** ✅

---

## 🔧 Use in Vercel

1. Copy your Railway URL
2. Go to Vercel → Settings → Environment Variables
3. Add: `VITE_API_URL` = `https://your-app.up.railway.app`
4. Redeploy

**Done!** 🎉

