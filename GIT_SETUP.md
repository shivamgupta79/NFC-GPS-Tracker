# Git Setup and Deployment Guide

## Step 1: Initialize Git Repository

If you haven't already initialized Git in this directory:

```bash
git init
```

## Step 2: Add All Files

```bash
git add .
```

## Step 3: Create Initial Commit

```bash
git commit -m "Initial commit: NFC Tracker Streamlit Application"
```

## Step 4: Create GitHub Repository

1. Go to [github.com](https://github.com) and sign in
2. Click the "+" icon in the top right
3. Select "New repository"
4. Fill in the details:
   - **Repository name**: `nfc-tracker-streamlit` (or your preferred name)
   - **Description**: "NFC Tag Tracking Application with GPS - Streamlit Dashboard"
   - **Visibility**: Public or Private (your choice)
   - **DO NOT** check "Initialize this repository with a README" (you already have one)
5. Click "Create repository"

## Step 5: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
git remote add origin https://github.com/YOUR_USERNAME/nfc-tracker-streamlit.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

## Step 6: Verify Upload

1. Refresh your GitHub repository page
2. You should see all your files uploaded
3. Verify these key files are present:
   - `streamlit_app.py`
   - `requirements.txt`
   - `database.py`
   - `api.py`
   - `export.py`
   - `README.md`

## Step 7: Deploy to Streamlit Cloud

Now that your code is on GitHub, follow the [DEPLOYMENT.md](DEPLOYMENT.md) guide to deploy to Streamlit Cloud.

## Future Updates

When you make changes to your code:

```bash
# Stage your changes
git add .

# Commit with a descriptive message
git commit -m "Description of your changes"

# Push to GitHub
git push origin main
```

Streamlit Cloud will automatically detect the changes and redeploy your app!

## Troubleshooting

### "fatal: not a git repository"
Run `git init` first.

### "remote origin already exists"
If you need to change the remote URL:
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/nfc-tracker-streamlit.git
```

### Authentication Issues
GitHub may require a Personal Access Token instead of password:
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Generate new token with `repo` scope
3. Use the token as your password when pushing

### Large Files
If you have large files (like the database), they're already in `.gitignore` and won't be uploaded.

## What Gets Uploaded

✅ **Included**:
- All Python files (`.py`)
- Configuration files (`requirements.txt`, `.streamlit/config.toml`)
- Static files (`static/nfc.html`)
- Documentation (`.md` files)

❌ **Excluded** (via `.gitignore`):
- Database files (`data/*.db`)
- Python cache (`__pycache__/`)
- Virtual environments (`venv/`, `env/`)
- Node modules (from original project)
- IDE settings

This is intentional - the database will be created fresh on Streamlit Cloud.
