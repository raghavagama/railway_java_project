# Easiest Way to Deploy (No Git Commands!)

## Use GitHub Desktop - No Command Line Needed!

### Step 1: Install GitHub Desktop

1. Go to: https://desktop.github.com/
2. Download and install
3. Sign in with your GitHub account (create one if needed)

### Step 2: Upload Your Project

1. Open GitHub Desktop
2. Click **"File"** → **"Add Local Repository"**
3. Click **"Choose"** button
4. Navigate to: `C:\Users\Raghavendra Priya G\projrcts`
5. Click **"Add Repository"**
6. You'll see your files listed
7. At the bottom, type a commit message: "Initial commit"
8. Click **"Commit to main"**
9. Click **"Publish repository"** (top bar)
10. Name it: `resume-analyzer`
11. Click **"Publish Repository"**

✅ **Your code is now on GitHub!**

### Step 3: Deploy Backend (Railway)

1. Go to: https://railway.app
2. Sign up/login (use GitHub account - easiest!)
3. Click **"New Project"**
4. Click **"Deploy from GitHub repo"**
5. Select your `resume-analyzer` repository
6. Railway will detect it's a Python project
7. **Important**: Set **Root Directory** to: `resume-analyzer-backend`
8. Railway will auto-deploy
9. Get your backend URL: `https://your-app.railway.app`

### Step 4: Deploy Frontend (Vercel)

1. Go to: https://vercel.com
2. Sign up/login (use GitHub account)
3. Click **"Add New Project"**
4. Import your `resume-analyzer` repository
5. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: (leave as root)
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
6. **Add Environment Variable**:
   - **Key**: `VITE_API_URL`
   - **Value**: Your Railway backend URL (from Step 3)
7. Click **"Deploy"**

### Step 5: Update Backend CORS

1. In Railway dashboard, go to your project
2. Click **"Variables"** tab
3. Add new variable:
   - **Key**: `FRONTEND_URL`
   - **Value**: Your Vercel frontend URL
4. Railway will auto-restart

### Step 6: Done! 🎉

Your app is now live:
- **Frontend**: `https://your-app.vercel.app`
- **Backend**: `https://your-app.railway.app`
- **API Docs**: `https://your-app.railway.app/docs`

---

## Summary

1. ✅ Install GitHub Desktop
2. ✅ Upload project to GitHub
3. ✅ Deploy backend on Railway
4. ✅ Deploy frontend on Vercel
5. ✅ Set environment variables
6. ✅ Share your app!

**No Git commands needed!** Everything is done through the web interface.

