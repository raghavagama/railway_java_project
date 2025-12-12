# How to View Railway Logs

## Where to See the CORS Configuration Messages

The message `✅ CORS regex pattern: https://.*\.vercel\.app` appears in **Railway Logs**.

## Step-by-Step: View Railway Logs

### Step 1: Go to Railway Dashboard
1. Open: https://railway.app
2. Log in to your account
3. You'll see your project: **adventurous-victory**

### Step 2: Open Your Service
1. Click on the project **adventurous-victory**
2. You'll see a service (usually shows "Python" or "FastAPI" or your app name)
3. **Click on the service** (the box/card, not the project settings)

### Step 3: Open Logs Tab
1. At the top, you'll see tabs: **Deployments**, **Metrics**, **Logs**, **Settings**, **Variables**
2. Click on **"Logs"** tab
3. You'll see a live stream of logs from your backend

### Step 4: Look for CORS Messages
Scroll through the logs and look for these messages:

```
==================================================
🚀 Resume Analyzer API Starting...
==================================================
✅ CORS origins configured: ['http://localhost:5173', 'http://127.0.0.1:5173']
✅ CORS regex pattern: https://.*\.vercel\.app
✅ Frontend URL configured: https://projrcts-rc3bq2da4-raghavagama-5013s-projects.vercel.app
```

## What You Should See

### If CORS is Configured Correctly:
You'll see messages like:
- `✅ CORS regex pattern: https://.*\.vercel\.app`
- `✅ CORS origins configured: [...]`
- `🚀 Resume Analyzer API Starting...`

### If CORS is NOT Configured:
You WON'T see these messages, which means:
- Railway is running old code without the CORS fix
- You need to deploy the latest code

## Other Useful Log Messages

When you upload a resume, you'll also see:
```
📥 POST /analyze-bulk - Received 1 file(s)
📄 File 1/1: Resume (1).pdf
   ✅ Read 12345 bytes
   🔍 Extracting text...
   ✅ Extracted 5000 characters
   🧮 Analyzing resume...
   ✅ Analysis complete!
      Score: 75.5/100
📤 Returning 1 result(s)
```

## Troubleshooting

### If Logs Are Empty:
1. Check if the service is running (green status indicator)
2. Check if there are any error messages
3. Try refreshing the logs page

### If You Don't See CORS Messages:
1. Railway is running old code
2. You need to push the latest code to GitHub
3. Or set the `FRONTEND_URL` environment variable

### If Logs Show Errors:
1. Look for red error messages
2. Common errors:
   - Import errors (missing dependencies)
   - Port binding errors
   - Module not found errors

## Quick Access

**Direct URL Pattern:**
- Railway Dashboard → Your Project → Your Service → Logs Tab
- Or: https://railway.app/project/YOUR_PROJECT_ID/service/YOUR_SERVICE_ID/logs

## Tips

- **Logs are real-time** - they update automatically
- **Scroll to bottom** - newest logs are at the bottom
- **Use search** - some log viewers have a search box to find specific messages
- **Check timestamps** - make sure logs are recent (not from old deployment)

