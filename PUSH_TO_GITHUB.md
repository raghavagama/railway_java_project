# How to Push Code to GitHub (So Railway Can Deploy)

## Why You Need This
Railway needs the latest code from GitHub to fix the CORS issue. Your code is correct locally, but Railway is running old code.

## Method 1: GitHub Desktop (Easiest - No Command Line)

### Step 1: Install GitHub Desktop
1. Download: https://desktop.github.com
2. Install and sign in with your GitHub account

### Step 2: Create GitHub Repository
1. Go to: https://github.com/new
2. Repository name: `resume-analyzer` (or any name)
3. Make it **Public** or **Private** (your choice)
4. **Don't** initialize with README
5. Click **"Create repository"**
6. Copy the repository URL (you'll need it)

### Step 3: Connect Local Folder to GitHub
1. Open **GitHub Desktop**
2. Click **File** → **Add Local Repository**
3. Click **"Choose..."** and select: `C:\Users\Raghavendra Priya G\projrcts`
4. If it asks to create a repository, click **"Create a Repository"**

### Step 4: Commit and Push
1. In GitHub Desktop, you'll see all your files
2. At bottom left, write commit message: `Fix CORS configuration for Vercel`
3. Click **"Commit to main"**
4. Click **"Publish repository"** (if first time) or **"Push origin"** (if already published)
5. Select the repository you created in Step 2
6. Click **"Publish Repository"**

### Step 5: Connect Railway to GitHub
1. Go to Railway: https://railway.app
2. Click your project
3. Go to **Settings** → **Source**
4. Click **"Connect GitHub Repo"**
5. Select your repository
6. Railway will auto-deploy!

## Method 2: Using Git Command Line

### Step 1: Install Git
1. Download: https://git-scm.com/download/win
2. Install with default options

### Step 2: Create GitHub Repository
1. Go to: https://github.com/new
2. Create a new repository (don't initialize with README)
3. Copy the repository URL

### Step 3: Initialize and Push
Open PowerShell in your project folder and run:

```powershell
cd "C:\Users\Raghavendra Priya G\projrcts"

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Fix CORS configuration for Vercel"

# Add remote (replace YOUR_REPO_URL with your GitHub repo URL)
git remote add origin YOUR_REPO_URL

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 4: Connect Railway
1. Go to Railway → Project → Settings → Source
2. Click "Connect GitHub Repo"
3. Select your repository
4. Railway will auto-deploy!

## Method 3: Manual Upload to GitHub (No Git Needed)

1. Go to: https://github.com/new
2. Create a new repository
3. Click **"uploading an existing file"**
4. Drag and drop all your project files
5. Click **"Commit changes"**
6. Connect Railway to this repository

## After Pushing to GitHub

1. **Railway will detect the push** and start deploying
2. **Wait 2-3 minutes** for deployment
3. **Check Railway Logs** for CORS configuration messages
4. **Test your Vercel app** - should work!

## Important Files to Push

Make sure these files are in GitHub:
- `resume-analyzer-backend/app/main.py` (with CORS fix)
- `resume-analyzer-backend/app/models.py`
- `resume-analyzer-backend/app/resume_analyzer.py`
- `resume-analyzer-backend/requirements.txt`
- `resume-analyzer-backend/railway.json`

## Verify Railway Deployment

After Railway deploys, check logs for:
```
✅ CORS regex pattern: https://.*\.vercel\.app
✅ CORS origins configured: [...]
🚀 Resume Analyzer API Starting...
```

If you see these messages, the CORS fix is deployed!

