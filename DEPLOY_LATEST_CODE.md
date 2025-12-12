# Deploy Latest Code to Railway

## The Problem
Railway is running old code without the CORS fix. You need to deploy the latest code.

## Solution Options

### Option 1: Push to GitHub (Best - Permanent Fix)

Since you don't have Git installed, use **GitHub Desktop**:

#### Step 1: Install GitHub Desktop
1. Download: https://desktop.github.com
2. Install and sign in with GitHub

#### Step 2: Create GitHub Repository
1. Go to: https://github.com/new
2. Repository name: `resume-analyzer`
3. Make it **Public** or **Private**
4. **Don't** check "Initialize with README"
5. Click **"Create repository"**
6. **Copy the repository URL** (you'll need it)

#### Step 3: Push Your Code
1. Open **GitHub Desktop**
2. Click **File** → **Add Local Repository**
3. Click **"Choose..."** button
4. Navigate to: `C:\Users\Raghavendra Priya G\projrcts`
5. Click **"Select Folder"**
6. If it asks to create a repository, click **"Create a Repository"**

#### Step 4: Commit and Push
1. In GitHub Desktop, you'll see all your files listed
2. At the bottom, write: `Fix CORS configuration`
3. Click **"Commit to main"**
4. Click **"Publish repository"** (top menu)
5. Select the repository you created
6. Click **"Publish Repository"**

#### Step 5: Connect Railway to GitHub
1. Go to Railway: https://railway.app
2. Click your project: **adventurous-victory**
3. Click your **Service**
4. Go to **Settings** tab
5. Look for **"Source"** or **"Connect GitHub"** section
6. Click **"Connect GitHub Repo"**
7. Select your repository: `resume-analyzer`
8. Railway will automatically deploy!

**Wait 2-3 minutes** for Railway to deploy, then check logs again.

---

### Option 2: Set Environment Variable (Temporary Fix)

This won't fix the CORS regex, but might help:

1. Go to Railway: https://railway.app
2. Project → Service → **Variables** tab
3. Add:
   - Name: `FRONTEND_URL`
   - Value: `https://projrcts-rc3bq2da4-raghavagama-5013s-projects.vercel.app`
4. Save - Railway will redeploy
5. Wait 2-3 minutes

**Note:** This is temporary. You still need to deploy the latest code for the CORS regex to work.

---

### Option 3: Manual File Upload (If Railway Supports It)

Some Railway setups allow file uploads, but this is rare. Check Railway Settings to see if there's a file upload option.

---

## Verify Deployment

After deploying:

1. **Check Railway Logs:**
   - Go to Railway → Service → **Logs** tab
   - Look for: `✅ CORS regex pattern: https://.*\.vercel\.app`
   - If you see this, the fix is deployed! ✅

2. **Test Your App:**
   - Go to your Vercel app
   - Try uploading a resume
   - Should work without CORS error!

---

## Why This Happened

- Your local code has the CORS fix ✅
- Railway is running old code ❌
- Railway needs the latest code from GitHub
- Once pushed to GitHub and connected, Railway auto-deploys

---

## Quick Checklist

- [ ] GitHub Desktop installed
- [ ] GitHub repository created
- [ ] Code pushed to GitHub
- [ ] Railway connected to GitHub repo
- [ ] Railway deployed (check logs)
- [ ] CORS messages visible in logs
- [ ] Test upload works

