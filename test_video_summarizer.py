#!/usr/bin/env python3
"""
Quick test script for Video Summarizer
Tests individual components and full integration
"""

import os
import sys

def test_imports():
    """Test if all required modules can be imported"""
    print("="*50)
    print("Test 1: Checking Imports")
    print("="*50)
    
    try:
        import torch
        import moviepy
        import gradio
        import openai
        from transformers import AutoProcessor, AutoModelForSpeechSeq2Seq
        from peft import PeftModel
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False


def test_video_processing():
    """Test video processing functions"""
    print("\n" + "="*50)
    print("Test 2: Video Processing Module")
    print("="*50)
    
    try:
        from videoprocessing import get_video_duration, format_timestamp
        print("✅ Video processing module imported")
        
        # Test timestamp formatting
        timestamp = format_timestamp(125.5)
        print(f"✅ Timestamp formatting works: {timestamp}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_summarize_module():
    """Test summarize module"""
    print("\n" + "="*50)
    print("Test 3: Summarize Module")
    print("="*50)
    
    try:
        from summarize import parse_timestamps_from_response, read_srt_file
        print("✅ Summarize module imported")
        
        # Test SRT reading (if file exists)
        if os.path.exists("transcription.srt"):
            content = read_srt_file("transcription.srt")
            if content:
                print(f"✅ SRT file reading works (read {len(content)} chars)")
        else:
            print("ℹ️  No transcription.srt found (this is OK)")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_asr_components():
    """Test ASR components"""
    print("\n" + "="*50)
    print("Test 4: ASR Components")
    print("="*50)
    
    try:
        from transcribe import detect_device
        device = detect_device()
        print(f"✅ Device detection works: {device}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_openrouter_api():
    """Test OpenRouter API connection"""
    print("\n" + "="*50)
    print("Test 5: OpenRouter API Connection")
    print("="*50)
    
    try:
        from openai import OpenAI
        
        api_key = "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"
        
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        
        print("✅ OpenRouter client created")
        print("ℹ️  To fully test API, you need to make an actual API call")
        print("   (This will consume API credits)")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_video_summarizer_class():
    """Test VideoSummarizer class initialization"""
    print("\n" + "="*50)
    print("Test 6: VideoSummarizer Class")
    print("="*50)
    
    try:
        from video_summarizer import VideoSummarizer
        
        api_key = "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"
        
        summarizer = VideoSummarizer(
            openrouter_api_key=api_key,
            openrouter_model="kwaipilot/kat-coder-pro:free"
        )
        
        print("✅ VideoSummarizer initialized")
        print(f"   ASR loaded: {summarizer._asr_loaded}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_directories():
    """Test if required directories exist or can be created"""
    print("\n" + "="*50)
    print("Test 7: Directory Setup")
    print("="*50)
    
    try:
        # Test clips directory
        clips_dir = "/tmp/clips"
        os.makedirs(clips_dir, exist_ok=True)
        if os.path.exists(clips_dir):
            print(f"✅ Clips directory ready: {clips_dir}")
        
        # Test local clips directory
        local_clips = "clips"
        os.makedirs(local_clips, exist_ok=True)
        if os.path.exists(local_clips):
            print(f"✅ Local clips directory ready: {local_clips}")
        
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_ffmpeg():
    """Test if FFmpeg is available"""
    print("\n" + "="*50)
    print("Test 8: FFmpeg Check")
    print("="*50)
    
    # First check for imageio_ffmpeg (bundled with moviepy)
    try:
        import imageio_ffmpeg
        ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
        if os.path.exists(ffmpeg_path):
            print(f"✅ FFmpeg found via imageio_ffmpeg: {ffmpeg_path}")
            # Set environment variable for MoviePy to use it
            os.environ['FFMPEG_BINARY'] = ffmpeg_path
            return True
    except Exception as e:
        print(f"⚠️  imageio_ffmpeg check failed: {e}")
    
    # Fallback: check system FFmpeg
    import subprocess
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            version_line = result.stdout.split('\n')[0]
            print(f"✅ System FFmpeg found: {version_line}")
            return True
    except FileNotFoundError:
        pass
    except Exception as e:
        print(f"⚠️  System FFmpeg check failed: {e}")
    
    print("❌ FFmpeg not found")
    print("   Note: imageio_ffmpeg should be installed with moviepy")
    return False


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("🧪 Video Summarizer - Component Tests")
    print("="*60)
    
    tests = [
        ("Imports", test_imports),
        ("Video Processing", test_video_processing),
        ("Summarize Module", test_summarize_module),
        ("ASR Components", test_asr_components),
        ("OpenRouter API", test_openrouter_api),
        ("VideoSummarizer Class", test_video_summarizer_class),
        ("Directories", test_directories),
        ("FFmpeg", test_ffmpeg),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ Test '{name}' failed with exception: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "="*60)
    print("📊 Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready to use.")
        print("\nNext steps:")
        print("  1. Run: python ui.py")
        print("  2. Or use: ./run_video_summarizer.sh")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please fix issues before using.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

