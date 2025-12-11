# Deploy Resume Analyzer Online

This guide covers deploying both frontend and backend to make your app accessible online.

---

## Deployment Options

### Option 1: Railway (Recommended - Easiest)
- ✅ Free tier available
- ✅ Easy setup
- ✅ Can host both frontend and backend
- ✅ Automatic HTTPS

### Option 2: Render
- ✅ Free tier available
- ✅ Good for beginners
- ✅ Separate frontend/backend

### Option 3: Vercel (Frontend) + Railway/Render (Backend)
- ✅ Vercel is excellent for React apps
- ✅ Free tier
- ✅ Easy frontend deployment

---

## Option 1: Deploy with Railway (Recommended)

### Prerequisites
1. GitHub account
2. Railway account (sign up at https://railway.app)

### Step 1: Push Code to GitHub

```powershell
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Resume Analyzer"

# Create repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/resume-analyzer.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy Backend on Railway

1. Go to https://railway.app
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Choose your repository
5. Railway will detect it's Python
6. Add these environment variables (if needed):
   - `PORT=8000` (Railway sets this automatically)
7. Railway will automatically:
   - Install dependencies from `requirements.txt`
   - Run `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
8. Get your backend URL (e.g., `https://your-app.railway.app`)

### Step 3: Update Backend CORS

Update `resume-analyzer-backend/app/main.py`:

```python
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://your-frontend-domain.vercel.app",  # Add your frontend URL
    "https://*.vercel.app",  # Allow all Vercel subdomains
    "https://*.railway.app",  # Allow all Railway subdomains
]
```

### Step 4: Deploy Frontend on Vercel

1. Go to https://vercel.com
2. Sign up/login with GitHub
3. Click "Add New Project"
4. Import your GitHub repository
5. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: (leave as root)
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
6. Add environment variable:
   - `VITE_API_URL=https://your-backend.railway.app`
7. Deploy!

### Step 5: Update Frontend API URL

Create `src/config.ts`:

```typescript
export const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
```

Update `src/components/ResumeUpload.tsx`:

```typescript
import { API_URL } from '../config';

// In handleSubmit:
const response = await axios.post<ResumeResult[]>(
  `${API_URL}/analyze-bulk`,
  formData,
  // ...
);
```

---

## Option 2: Deploy with Render

### Backend on Render

1. Go to https://render.com
2. Sign up/login
3. Click "New +" → "Web Service"
4. Connect your GitHub repo
5. Configure:
   - **Name**: resume-analyzer-backend
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Root Directory**: `resume-analyzer-backend`
6. Add environment variable: `PORT=8000`
7. Deploy!

### Frontend on Render

1. Click "New +" → "Static Site"
2. Connect GitHub repo
3. Configure:
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `dist`
   - **Root Directory**: (root of repo)
4. Deploy!

---

## Option 3: Quick Deploy Scripts

### For Railway Backend

Create `railway.json` in `resume-analyzer-backend/`:

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "uvicorn app.main:app --host 0.0.0.0 --port $PORT",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

### For Vercel Frontend

Create `vercel.json` in project root:

```json
{
  "buildCommand": "npm run build",
  "outputDirectory": "dist",
  "framework": "vite",
  "rewrites": [
    {
      "source": "/(.*)",
      "destination": "/index.html"
    }
  ]
}
```

---

## Important: Update CORS for Production

Update `resume-analyzer-backend/app/main.py`:

```python
from fastapi.middleware.cors import CORSMiddleware

# Get frontend URL from environment or use default
import os
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    FRONTEND_URL,
    # Add your production frontend URLs
    "https://your-app.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## Environment Variables

### Backend (Railway/Render)
- `PORT=8000` (usually auto-set)
- `FRONTEND_URL=https://your-frontend.vercel.app`

### Frontend (Vercel)
- `VITE_API_URL=https://your-backend.railway.app`

---

## Testing After Deployment

1. **Backend**: Visit `https://your-backend.railway.app`
   - Should see: `{"message": "Resume Analyzer API is running"}`
   - Docs: `https://your-backend.railway.app/docs`

2. **Frontend**: Visit `https://your-app.vercel.app`
   - Should see your app
   - Try uploading a resume

---

## Troubleshooting

### CORS Errors
- Make sure backend CORS includes your frontend URL
- Check browser console for specific error

### API Not Found
- Verify `VITE_API_URL` is set correctly
- Check backend is running and accessible

### Build Failures
- Check build logs in deployment platform
- Ensure all dependencies are in `package.json` and `requirements.txt`

---

## Free Tier Limits

### Railway
- $5 free credit/month
- 500 hours runtime/month
- Good for small projects

### Vercel
- Unlimited deployments
- 100GB bandwidth/month
- Perfect for frontend

### Render
- Free tier available
- Spins down after inactivity
- Good for testing

---

## Quick Start Checklist

- [ ] Push code to GitHub
- [ ] Deploy backend (Railway/Render)
- [ ] Get backend URL
- [ ] Update frontend API URL
- [ ] Update backend CORS
- [ ] Deploy frontend (Vercel)
- [ ] Test both URLs
- [ ] Share your app! 🎉

---

## Example URLs After Deployment

- **Backend**: `https://resume-analyzer-api.railway.app`
- **Frontend**: `https://resume-analyzer.vercel.app`
- **API Docs**: `https://resume-analyzer-api.railway.app/docs`

Your app will be accessible to anyone with these URLs!

