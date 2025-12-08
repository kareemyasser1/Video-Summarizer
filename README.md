---
title: Video Summarizer - Arabic Edition
emoji: 🎬
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 4.0.0
app_file: app.py
pinned: false
---

# 🎬 Video Summarizer - Arabic Edition

AI-powered video summarizer using Arabic Whisper ASR + OpenRouter API for intelligent highlight detection.

## ✨ Features

- 🎤 **Arabic Speech Recognition**: Fine-tuned Whisper model with LoRA for Egyptian Arabic
- 🤖 **AI-Powered Highlights**: OpenRouter API identifies meaningful video segments
- ✂️ **Automatic Clip Generation**: Creates highlight clips from identified segments
- 🌐 **Web Interface**: Gradio-based UI for easy video processing

## 🚀 Usage

1. Upload your Arabic video file
2. Choose how many highlight clips you want (1-5)
3. Click "Generate Shorts"
4. The system will:
   - Extract audio from video
   - Transcribe using Arabic Whisper model
   - Analyze transcript with AI to find highlights
   - Generate short video clips

## 📋 Limitations

- Maximum file size: 20 MB
- Maximum duration: 12 minutes
- Number of clips: 1-5

## ⚙️ Technical Details

- **ASR Model**: Whisper-small + LoRA (Arabic Egyptian dialect)
- **AI Analysis**: OpenRouter API (kwaipilot/kat-coder-pro:free)
- **Video Processing**: MoviePy
