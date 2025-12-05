"""
Main Video Summarizer Module
Integrates Arabic ASR with OpenRouter API for video summarization
"""

import torch
import os
import tempfile
import json
from transformers import AutoProcessor, AutoModelForSpeechSeq2Seq, pipeline
from peft import PeftModel
from videoprocessing import (
    extract_audio_from_video,
    load_audio_for_transcription,
    create_video_clip,
    get_video_duration
)
from summarize import get_highlights_from_openrouter, read_srt_file
from transcribe import (
    detect_device,
    load_model,
    create_pipeline,
    transcribe,
    create_srt
)


class VideoSummarizer:
    """Main class for video summarization"""
    
    def __init__(self, openrouter_api_key, base_model="openai/whisper-small", 
                 lora_model="AzzamAhmed/whisper-arabic-egyptian-peft-42-improved-V2",
                 openrouter_model="kwaipilot/kat-coder-pro:free"):
        """
        Initialize the Video Summarizer
        
        Args:
            openrouter_api_key: OpenRouter API key
            base_model: Base Whisper model
            lora_model: LoRA fine-tuned model
            openrouter_model: OpenRouter model to use
        """
        self.openrouter_api_key = openrouter_api_key
        self.openrouter_model = openrouter_model
        self.base_model = base_model
        self.lora_model = lora_model
        
        # Initialize ASR components
        self.device = None
        self.model = None
        self.processor = None
        self.asr = None
        self._asr_loaded = False
    
    def load_asr_model(self):
        """Load the Arabic ASR model (lazy loading)"""
        if self._asr_loaded:
            return
        
        print("="*50)
        print("🎤 Loading Arabic ASR Model")
        print("="*50)
        
        self.device = detect_device()
        self.model, self.processor = load_model(
            self.device, 
            self.base_model, 
            self.lora_model
        )
        self.asr = create_pipeline(self.model, self.processor, self.device)
        self._asr_loaded = True
    
    def process_video(self, video_path, num_clips=3, output_dir="clips"):
        """
        Process video: extract audio, transcribe, get highlights, create clips
        
        Args:
            video_path: Path to input video file
            num_clips: Number of highlight clips to generate
            output_dir: Directory to save clips
        
        Returns:
            List of paths to created video clips
        """
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Step 1: Extract audio from video
        print("\n" + "="*50)
        print("📹 Step 1: Extracting Audio")
        print("="*50)
        
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_audio:
            audio_path = tmp_audio.name
        
        try:
            extract_audio_from_video(video_path, audio_path)
            
            # Step 2: Transcribe audio
            print("\n" + "="*50)
            print("🎙️ Step 2: Transcribing Audio")
            print("="*50)
            
            if not self._asr_loaded:
                self.load_asr_model()
            
            audio_data = load_audio_for_transcription(audio_path)
            result = transcribe(audio_data, self.asr)
            
            if result is None:
                raise ValueError("Transcription failed")
            
            # Step 3: Create SRT file
            print("\n" + "="*50)
            print("📝 Step 3: Creating SRT File")
            print("="*50)
            
            srt_path = os.path.join(output_dir, "transcription.srt")
            create_srt(result, srt_path)
            
            # Step 4: Get highlights from OpenRouter
            print("\n" + "="*50)
            print("🤖 Step 4: Analyzing with OpenRouter")
            print("="*50)
            
            transcript_text = read_srt_file(srt_path)
            segments = get_highlights_from_openrouter(
                transcript_text,
                num_clips=num_clips,
                api_key=self.openrouter_api_key,
                model=self.openrouter_model
            )
            
            if not segments:
                print("⚠️  No segments returned from OpenRouter, creating default segments")
                # Create default segments (divide video into equal parts)
                video_duration = get_video_duration(video_path)
                if video_duration:
                    segment_duration = video_duration / num_clips
                    segments = []
                    for i in range(num_clips):
                        start = i * segment_duration
                        end = min((i + 1) * segment_duration, video_duration)
                        segments.append({
                            'start': start,
                            'end': end,
                            'text': f"Segment {i+1}"
                        })
            
            # Save segments information for reference (even if clips fail)
            segments_path = os.path.join(output_dir, "segments.json")
            with open(segments_path, 'w', encoding='utf-8') as f:
                json.dump(segments, f, indent=2, ensure_ascii=False)
            print(f"💾 Saved segments info to: {segments_path}")
            
            # Step 5: Create video clips
            print("\n" + "="*50)
            print("✂️  Step 5: Creating Video Clips")
            print("="*50)
            
            clip_paths = []
            failed_segments = []
            for i, segment in enumerate(segments):
                start = segment['start']
                end = segment['end']
                
                # Ensure valid timestamps
                video_duration = get_video_duration(video_path)
                if video_duration:
                    start = max(0, min(start, video_duration - 1))
                    end = max(start + 1, min(end, video_duration))
                
                clip_filename = f"clip_{i+1:02d}_{int(start)}s_{int(end)}s.mp4"
                clip_path = os.path.join(output_dir, clip_filename)
                
                try:
                    create_video_clip(video_path, start, end, clip_path)
                    clip_paths.append(clip_path)
                except Exception as e:
                    error_msg = str(e)
                    print(f"⚠️  Failed to create clip {i+1}: {error_msg}")
                    failed_segments.append({
                        'segment_num': i + 1,
                        'start': start,
                        'end': end,
                        'text': segment.get('text', ''),
                        'error': error_msg
                    })
            
            # Save failed segments info
            if failed_segments:
                failed_path = os.path.join(output_dir, "failed_segments.json")
                with open(failed_path, 'w', encoding='utf-8') as f:
                    json.dump(failed_segments, f, indent=2, ensure_ascii=False)
                print(f"⚠️  Saved {len(failed_segments)} failed segment(s) info to: {failed_path}")
            
            print(f"\n✅ Created {len(clip_paths)} video clips")
            return clip_paths
        
        finally:
            # Clean up temporary audio file
            if os.path.exists(audio_path):
                os.remove(audio_path)

