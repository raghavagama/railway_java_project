# Quick Guide: Find Railway Logs

## Where to See: `✅ CORS regex pattern: https://.*\.vercel\.app`

This message appears in **Railway Service Logs**.

## Quick Steps:

1. **Go to:** https://railway.app
2. **Click:** Your project (adventurous-victory)
3. **Click:** Your service (the Python/FastAPI box)
4. **Click:** **"Logs"** tab (at the top)
5. **Look for:** The CORS messages in the log output

## Visual Guide:

```
Railway Dashboard
  └── Your Project (adventurous-victory)
      └── Your Service (Python/FastAPI)
          └── Tabs: [Deployments] [Metrics] [Logs] [Settings] [Variables]
                                              ↑
                                          Click here!
```

## What You'll See in Logs:

When the backend starts, you'll see:

```
==================================================
🚀 Resume Analyzer API Starting...
==================================================
✅ CORS origins configured: ['http://localhost:5173', 'http://127.0.0.1:5173']
✅ CORS regex pattern: https://.*\.vercel\.app
```

## If You DON'T See These Messages:

❌ **Problem:** Railway is running old code without the CORS fix

✅ **Solution:** 
1. Push latest code to GitHub
2. Railway will auto-deploy
3. Check logs again after 2-3 minutes

## Alternative: Check via API

You can also verify the backend is running by visiting:
- `https://projrcts-production.up.railway.app/`
- Should show: `{"message":"Resume Analyzer API is running"}`

But the CORS configuration messages only appear in Railway Logs.

