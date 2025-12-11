# Fix Railway Deployment Error

## Problem
Railway deployment fails with:
```
npm error `npm ci` can only install packages when your package.json and package-lock.json are in sync.
npm error Missing: tailwindcss@3.4.19 from lock file
```

## Solution

The `package-lock.json` is out of sync with `package.json`. You need to update it.

### Step 1: Update package-lock.json

**In your project root** (not backend folder):

```powershell
cd C:\Users\Raghavendra Priya G\projrcts
cmd /c npm install
```

This will update `package-lock.json` to include all packages from `package.json`.

### Step 2: Commit the Updated Lock File

If using GitHub Desktop:
1. You'll see `package-lock.json` has changes
2. Commit message: "Update package-lock.json"
3. Click "Commit to main"
4. Click "Push origin" to upload to GitHub

If using Git:
```powershell
git add package-lock.json
git commit -m "Update package-lock.json"
git push
```

### Step 3: Redeploy on Railway

Railway will automatically detect the new commit and redeploy. The build should now succeed!

---

## Why This Happened

- `package.json` has `tailwindcss`, `postcss`, `autoprefixer`
- But `package-lock.json` was created before these were added
- Railway uses `npm ci` which requires exact sync
- `npm install` updates the lock file to match `package.json`

---

## Quick Fix Commands

```powershell
# Navigate to project root
cd C:\Users\Raghavendra Priya G\projrcts

# Update lock file
cmd /c npm install

# If using Git, commit and push
git add package-lock.json
git commit -m "Fix package-lock.json sync"
git push
```

---

## Verify

After updating, check that `package-lock.json` includes:
- `tailwindcss`
- `postcss`
- `autoprefixer`

You can search the file for these package names.

