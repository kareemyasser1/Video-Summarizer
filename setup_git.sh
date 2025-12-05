#!/bin/bash

# Setup script to push code to GitHub
# Run this script: bash setup_git.sh

echo "🚀 Setting up Git repository..."

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    git init
    echo "✅ Git initialized"
else
    echo "✅ Git already initialized"
fi

# Add remote (will update if already exists)
git remote remove origin 2>/dev/null
git remote add origin https://github.com/kareemyasser1/Video-Summarizer.git
echo "✅ Remote added"

# Add all files (respecting .gitignore)
git add .
echo "✅ Files staged"

# Check if there are changes to commit
if git diff --staged --quiet; then
    echo "⚠️  No changes to commit"
else
    # Commit
    git commit -m "Initial commit: Video Summarizer with Arabic ASR and OpenRouter integration"
    echo "✅ Changes committed"
fi

# Push to GitHub
echo "📤 Pushing to GitHub..."
git branch -M main
git push -u origin main

echo "✅ Done! Your code is now on GitHub: https://github.com/kareemyasser1/Video-Summarizer"

