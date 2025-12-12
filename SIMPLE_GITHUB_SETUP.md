# Simple GitHub Setup - Step by Step

## Why You Need This
Railway needs your code from GitHub to deploy the CORS fix. Here's the easiest way:

## Step 1: Install GitHub Desktop (5 minutes)

1. **Download:**
   - Go to: https://desktop.github.com
   - Click **"Download for Windows"**
   - Run the installer
   - Follow the installation wizard

2. **Sign In:**
   - Open GitHub Desktop
   - Sign in with your GitHub account
   - (Create one at github.com if you don't have it)

## Step 2: Create Repository on GitHub (2 minutes)

1. **Go to:** https://github.com/new
2. **Repository name:** `resume-analyzer` (or any name you like)
3. **Description:** (optional) "Resume Analyzer App"
4. **Visibility:**
   - Choose **Public** (free, anyone can see)
   - OR **Private** (only you can see)
5. **IMPORTANT:** 
   - ❌ **Don't** check "Add a README file"
   - ❌ **Don't** check "Add .gitignore"
   - ❌ **Don't** check "Choose a license"
6. **Click:** "Create repository"
7. **Copy the repository URL** (you'll see it on the next page)

## Step 3: Add Your Project to GitHub Desktop (3 minutes)

1. **Open GitHub Desktop**
2. **Click:** File → Add Local Repository
3. **Click:** "Choose..." button
4. **Navigate to:** `C:\Users\Raghavendra Priya G\projrcts`
5. **Click:** "Select Folder"
6. If it asks "This directory does not appear to be a Git repository", click:
   - **"Create a Repository"**
   - Repository name: `resume-analyzer`
   - Click "Create Repository"

## Step 4: Commit Your Code (2 minutes)

1. In GitHub Desktop, you'll see all your files on the left
2. **At the bottom left**, you'll see a text box
3. **Type:** `Fix CORS configuration and deploy to Railway`
4. **Click:** "Commit to main" button (bottom left)

## Step 5: Push to GitHub (2 minutes)

1. **Click:** "Publish repository" button (top center)
2. **Repository name:** `resume-analyzer` (or your chosen name)
3. **Description:** (optional) "Resume Analyzer App"
4. **Keep this code private:** (check if you want private, uncheck for public)
5. **Click:** "Publish Repository"
6. **Wait** for it to upload (you'll see progress)

## Step 6: Connect Railway to GitHub (3 minutes)

1. **Go to:** https://railway.app
2. **Click:** Your project: **adventurous-victory**
3. **Click:** Your service (Python/FastAPI)
4. **Click:** **Settings** tab
5. **Scroll down** to find **"Source"** section
6. **Click:** "Connect GitHub Repo" or "Change Source"
7. **Select:** Your repository (`resume-analyzer`)
8. **Click:** "Deploy" or "Connect"
9. **Railway will start deploying!** (you'll see progress)

## Step 7: Wait and Verify (3 minutes)

1. **Wait 2-3 minutes** for Railway to deploy
2. **Go to:** Railway → Service → **Logs** tab
3. **Look for:**
   ```
   ✅ CORS regex pattern: https://.*\.vercel\.app
   ```
4. **If you see it:** ✅ Success! The fix is deployed!
5. **Test your Vercel app** - upload a resume, should work!

## Total Time: ~20 minutes

## Troubleshooting

### "Repository already exists"
- Use a different name for your repository
- Or delete the old one on GitHub first

### "Can't find the folder"
- Make sure you're selecting: `C:\Users\Raghavendra Priya G\projrcts`
- The folder should contain: `src`, `resume-analyzer-backend`, `package.json`, etc.

### "Railway can't connect to GitHub"
- Make sure you're logged into GitHub in Railway
- Go to Railway Settings → Integrations → GitHub
- Authorize Railway to access your repositories

### "No CORS messages in logs after deploy"
- Wait a bit longer (deployment can take 3-5 minutes)
- Check if there are any error messages in Railway logs
- Make sure the deployment status is "Active" (green)

## Need Help?

If you get stuck at any step, let me know which step and what error you see!

