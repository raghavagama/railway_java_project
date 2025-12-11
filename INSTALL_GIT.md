# Install Git for Windows

## Option 1: Install Git (Recommended)

### Download and Install

1. **Download Git for Windows:**
   - Go to: https://git-scm.com/download/win
   - Download the installer (it will auto-detect 64-bit or 32-bit)

2. **Run the Installer:**
   - Click "Next" through the setup
   - **Important**: Keep default options
   - When asked about "Adjusting your PATH environment", choose:
     - ✅ **"Git from the command line and also from 3rd-party software"**
   - Click "Next" through remaining steps
   - Click "Install"

3. **Verify Installation:**
   - Close and reopen PowerShell
   - Run: `git --version`
   - You should see: `git version 2.x.x`

4. **Configure Git (First Time):**
   ```powershell
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

### After Installation

Close and reopen PowerShell, then try:
```powershell
git init
git --version
```

---

## Option 2: Use GitHub Desktop (Easier - No Command Line)

### Download GitHub Desktop

1. Go to: https://desktop.github.com/
2. Download and install GitHub Desktop
3. Sign in with your GitHub account

### Upload Your Project

1. Open GitHub Desktop
2. Click "File" → "Add Local Repository"
3. Click "Choose" and select your project folder: `C:\Users\Raghavendra Priya G\projrcts`
4. Click "Publish repository"
5. Choose a name (e.g., "resume-analyzer")
6. Click "Publish Repository"

**That's it!** Your code is now on GitHub.

---

## Option 3: Manual Upload to GitHub (No Git Needed)

1. **Create Repository on GitHub:**
   - Go to https://github.com
   - Click "+" → "New repository"
   - Name it: `resume-analyzer`
   - Click "Create repository"

2. **Upload Files:**
   - On the repository page, click "uploading an existing file"
   - Drag and drop all your project files
   - Click "Commit changes"

**Note**: This method works but you'll need to re-upload files for updates.

---

## Recommended: GitHub Desktop

**GitHub Desktop is the easiest option** - no command line needed!

1. Install: https://desktop.github.com/
2. Sign in
3. Add your project folder
4. Publish to GitHub
5. Then deploy on Railway/Vercel

---

## After Git is Installed

Once Git is working, you can use these commands:

```powershell
# Initialize repository
git init

# Add all files
git add .

# Commit
git commit -m "Resume Analyzer App"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/resume-analyzer.git

# Push to GitHub
git push -u origin main
```

