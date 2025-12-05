# 🚀 GitHub Setup Instructions

Follow these steps to upload your code to GitHub.

## Step 1: Fix Xcode License (if needed)

If you see Xcode license errors, run this first:
```bash
sudo xcodebuild -license
```
Press `space` to scroll through the license, then type `agree` at the end.

## Step 2: Run the Setup Script

I've created a setup script for you. Run:

```bash
cd /Users/kareemyasser/Downloads/Graduation
bash setup_git.sh
```

## Step 3: Manual Setup (Alternative)

If the script doesn't work, run these commands manually:

```bash
cd /Users/kareemyasser/Downloads/Graduation

# Initialize git
git init

# Add remote repository
git remote add origin https://github.com/kareemyasser1/Video-Summarizer.git

# Add all files (respecting .gitignore)
git add .

# Commit
git commit -m "Initial commit: Video Summarizer with Arabic ASR and OpenRouter integration"

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 4: Authentication

When you run `git push`, you may be prompted for authentication:

### Option A: Personal Access Token (Recommended)
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate a new token with `repo` scope
3. Use the token as your password when prompted

### Option B: SSH Key
1. Generate SSH key: `ssh-keygen -t ed25519 -C "your_email@example.com"`
2. Add to GitHub: Settings → SSH and GPG keys → New SSH key
3. Change remote URL: `git remote set-url origin git@github.com:kareemyasser1/Video-Summarizer.git`

## Files Included

The following files will be uploaded:
- ✅ All Python scripts (`*.py`)
- ✅ Jupyter notebooks (`*.ipynb`)
- ✅ `requirements.txt`
- ✅ `README.md`
- ✅ `.gitignore`

## Files Excluded (by .gitignore)

- ❌ `venv/` (virtual environment)
- ❌ `__pycache__/` (Python cache)
- ❌ `*.srt` (generated transcriptions)
- ❌ `clips/` (generated video clips)
- ❌ `*.mp3`, `*.mp4`, `*.wav` (media files)
- ❌ `.env` (environment variables with API keys)

## Verify Upload

After pushing, visit:
https://github.com/kareemyasser1/Video-Summarizer

You should see all your files there!

## Troubleshooting

### Error: "repository not found"
- Make sure the repository exists on GitHub
- Check that you have write access to the repository
- Verify the repository URL is correct

### Error: "authentication failed"
- Use a Personal Access Token instead of password
- Or set up SSH keys

### Error: "Xcode license"
- Run: `sudo xcodebuild -license` and agree to the terms

