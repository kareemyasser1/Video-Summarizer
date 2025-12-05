"""
Video Processing Module
Extracts audio from video and creates video clips
"""

import os
import librosa
from moviepy import VideoFileClip  # MoviePy 2.x uses direct import
import datetime

# Configure FFmpeg to use imageio_ffmpeg if available
try:
    import imageio_ffmpeg
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
    if os.path.exists(ffmpeg_path):
        os.environ['FFMPEG_BINARY'] = ffmpeg_path
        os.environ['IMAGEIO_FFMPEG_EXE'] = ffmpeg_path
except Exception:
    pass  # Will use system FFmpeg if available


def extract_audio_from_video(video_path, output_audio_path=None):
    """
    Extract audio from video file
    
    Args:
        video_path: Path to input video file
        output_audio_path: Path to save extracted audio (optional)
    
    Returns:
        Path to extracted audio file
    """
    if output_audio_path is None:
        output_audio_path = video_path.rsplit('.', 1)[0] + '_audio.wav'
    
    print(f"📹 Extracting audio from video: {video_path}")
    
    try:
        video = VideoFileClip(video_path)
        audio = video.audio
        
        if audio is None:
            raise ValueError("Video file has no audio track")
        
        audio.write_audiofile(output_audio_path)
        audio.close()
        video.close()
        
        print(f"✅ Audio extracted: {output_audio_path}")
        return output_audio_path
    
    except Exception as e:
        print(f"❌ Error extracting audio: {str(e)}")
        raise


def load_audio_for_transcription(audio_path):
    """
    Load audio file for transcription using librosa
    
    Args:
        audio_path: Path to audio file
    
    Returns:
        Dictionary with 'raw' audio array and 'sampling_rate'
    """
    print(f"📁 Loading audio: {audio_path}")
    
    try:
        audio_array, sampling_rate = librosa.load(audio_path, sr=16000)  # Whisper uses 16kHz
        duration = len(audio_array) / sampling_rate
        print(f"✅ Audio loaded: {duration:.2f} seconds, {sampling_rate} Hz")
        
        return {"raw": audio_array, "sampling_rate": sampling_rate}
    
    except Exception as e:
        print(f"❌ Error loading audio: {str(e)}")
        raise


def create_video_clip(video_path, start_time, end_time, output_path):
    """
    Create a video clip from the original video
    
    Args:
        video_path: Path to original video file
        start_time: Start time in seconds
        end_time: End time in seconds
        output_path: Path to save the clip
    
    Returns:
        Path to created clip
    """
    try:
        print(f"✂️  Creating clip: {start_time:.2f}s - {end_time:.2f}s")
        
        video = VideoFileClip(video_path)
        # MoviePy 2.x uses subclipped() instead of subclip()
        clip = video.subclipped(start_time, end_time)
        clip.write_videofile(
            output_path,
            codec='libx264',
            audio_codec='aac'
        )
        clip.close()
        video.close()
        
        print(f"✅ Clip created: {output_path}")
        return output_path
    
    except Exception as e:
        print(f"❌ Error creating clip: {str(e)}")
        raise


def format_timestamp(seconds):
    """Format seconds to HH:MM:SS"""
    td = datetime.timedelta(seconds=float(seconds))
    hours, remainder = divmod(td.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{int(hours):02d}:{int(minutes):02d}:{int(seconds):02d}"


def get_video_duration(video_path):
    """Get video duration in seconds"""
    try:
        video = VideoFileClip(video_path)
        duration = video.duration
        video.close()
        return duration
    except Exception as e:
        print(f"❌ Error getting video duration: {str(e)}")
        return None

