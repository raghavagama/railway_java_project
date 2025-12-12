# Deploy to Railway Using CLI (Alternative Method)

## Why Use Railway CLI?
- Direct deployment without GitHub
- Faster than setting up GitHub
- Works if you have Node.js installed

## Step 1: Install Railway CLI

### Option A: Using npm (if you have Node.js)
```powershell
npm install -g @railway/cli
```

### Option B: Download Binary
1. Go to: https://railway.app/cli
2. Download Windows version
3. Extract and add to PATH

## Step 2: Login to Railway
```powershell
railway login
```
This opens a browser - log in with your Railway account.

## Step 3: Link to Your Project
```powershell
cd "C:\Users\Raghavendra Priya G\projrcts\resume-analyzer-backend"
railway link
```
Select your project: **adventurous-victory**

## Step 4: Deploy
```powershell
railway up
```
This uploads your code and deploys it!

## Step 5: Verify
1. Check Railway logs for CORS messages
2. Test your Vercel app

## Troubleshooting

### "railway: command not found"
- Make sure Railway CLI is installed
- Add Railway CLI to your PATH
- Or use full path to railway.exe

### "Not logged in"
- Run `railway login` again
- Make sure you're logged into Railway in browser

### "No project found"
- Make sure you're in the `resume-analyzer-backend` folder
- Run `railway link` and select your project

## Alternative: Use Railway Web Interface

If CLI doesn't work:
1. Go to Railway dashboard
2. Check if there's a "Deploy" or "Upload" button
3. Some Railway setups allow direct file upload

