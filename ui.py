"""
Gradio UI for Video Summarizer
"""

import gradio as gr
import os
import json
import shutil
import tempfile
from video_summarizer import VideoSummarizer
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get OpenRouter API key from environment or use default
OPENROUTER_API_KEY = os.getenv(
    "OPENROUTER_API_KEY", 
    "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"
)

# Initialize summarizer (lazy loading)
summarizer = None


def initialize_summarizer():
    """Initialize the summarizer (lazy loading)"""
    global summarizer
    if summarizer is None:
        summarizer = VideoSummarizer(
            openrouter_api_key=OPENROUTER_API_KEY,
            openrouter_model="kwaipilot/kat-coder-pro:free"
        )
    return summarizer


def list_existing_clips(clips_dir="clips"):
    """
    List existing video clips in the clips directory
    
    Args:
        clips_dir: Directory to search for clips
    
    Returns:
        List of video clip paths and status message
    """
    try:
        if not os.path.exists(clips_dir):
            return [], f"📁 Clips directory not found: {clips_dir}"
        
        # Find all video files in the directory
        video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.webm']
        clip_paths = []
        
        for filename in os.listdir(clips_dir):
            file_path = os.path.join(clips_dir, filename)
            if os.path.isfile(file_path):
                # Check if it's a video file
                _, ext = os.path.splitext(filename.lower())
                if ext in video_extensions:
                    clip_paths.append(file_path)
        
        # Sort by filename for consistent ordering
        clip_paths.sort()
        
        if clip_paths:
            return clip_paths, f"✅ Found {len(clip_paths)} existing clip(s)!"
        else:
            return [], "📭 No video clips found in the clips directory"
    
    except Exception as e:
        error_msg = f"❌ Error listing clips: {str(e)}"
        print(error_msg)
        return [], error_msg


def view_identified_segments(clips_dir="clips"):
    """
    View identified segments (including failed ones) from the last processing run
    
    Args:
        clips_dir: Directory to search for segment files
    
    Returns:
        Formatted string with segment information
    """
    try:
        if not os.path.exists(clips_dir):
            return "📁 Clips directory not found"
        
        segments_path = os.path.join(clips_dir, "segments.json")
        failed_path = os.path.join(clips_dir, "failed_segments.json")
        
        output_lines = []
        
        # Load identified segments
        if os.path.exists(segments_path):
            with open(segments_path, 'r', encoding='utf-8') as f:
                segments = json.load(f)
            
            output_lines.append(f"📋 **Identified Segments ({len(segments)}):**\n")
            for i, seg in enumerate(segments, 1):
                start = seg.get('start', 0)
                end = seg.get('end', 0)
                text = seg.get('text', 'No description')
                duration = end - start
                output_lines.append(
                    f"  {i}. **{start:.2f}s - {end:.2f}s** ({duration:.2f}s)\n"
                    f"     {text}\n"
                )
        else:
            output_lines.append("📋 No segments file found\n")
        
        # Load failed segments
        if os.path.exists(failed_path):
            with open(failed_path, 'r', encoding='utf-8') as f:
                failed = json.load(f)
            
            if failed:
                output_lines.append(f"\n⚠️ **Failed to Create Clips ({len(failed)}):**\n")
                for seg in failed:
                    start = seg.get('start', 0)
                    end = seg.get('end', 0)
                    error = seg.get('error', 'Unknown error')
                    output_lines.append(
                        f"  • Segment {seg.get('segment_num', '?')}: "
                        f"{start:.2f}s - {end:.2f}s\n"
                        f"    Error: {error}\n"
                    )
        
        if len(output_lines) == 1 and "No segments file found" in output_lines[0]:
            return "📭 No segment information found. Process a video first."
        
        return "".join(output_lines)
    
    except Exception as e:
        error_msg = f"❌ Error reading segments: {str(e)}"
        print(error_msg)
        return error_msg


def process_video(video_file, num_clips):
    """
    Process video and generate clips
    
    Args:
        video_file: Uploaded video file
        num_clips: Number of clips to generate
    
    Returns:
        List of video clip paths and status message
    """
    if video_file is None:
        return None, "❌ Please upload a video file"
    
    try:
        # Validate inputs
        num_clips = int(num_clips)
        if num_clips < 1 or num_clips > 5:
            return None, "❌ Number of clips must be between 1 and 5"
        
        # Handle video file path (Gradio 6.x returns string directly)
        if isinstance(video_file, str):
            video_path = video_file
        elif hasattr(video_file, 'name'):
            video_path = video_file.name
        else:
            return None, "❌ Invalid video file format"
        
        # Check file size (20 MB limit)
        if os.path.exists(video_path):
            file_size_mb = os.path.getsize(video_path) / (1024 * 1024)
            if file_size_mb > 20:
                return None, f"❌ File size ({file_size_mb:.1f} MB) exceeds 20 MB limit"
        
        # Initialize summarizer
        summarizer = initialize_summarizer()
        
        # Use absolute path in current working directory (Gradio can access this)
        clips_dir = os.path.abspath("clips")
        os.makedirs(clips_dir, exist_ok=True)
        
        # Process video
        clip_paths = summarizer.process_video(
            video_path=video_path,
            num_clips=num_clips,
            output_dir=clips_dir
        )
        
        if not clip_paths:
            return None, "❌ Failed to generate clips"
        
        # Return clips (already in current directory, Gradio can access)
        return clip_paths, f"✅ Successfully generated {len(clip_paths)} clips!"
    
    except Exception as e:
        error_msg = f"❌ Error processing video: {str(e)}"
        print(error_msg)
        return None, error_msg


# Create Gradio interface
# Gradio 6.x compatibility - theme is set differently
demo = gr.Blocks(title="Video Summarizer - Arabic")

with demo:
    gr.Markdown("""
    # 🎬 Video Summarizer - Arabic Edition
    
    AI-powered tool that processes Arabic videos and automatically generates short highlight clips.
    
    **Features:**
    - 🎤 Arabic speech recognition using Whisper + LoRA
    - 🤖 AI-powered highlight detection via OpenRouter
    - ✂️ Automatic video clip generation
    
    **Limitations:**
    - Maximum file size: 20 MB
    - Maximum duration: 12 minutes
    - Number of clips: 1-5
    """)
    
    with gr.Row():
        with gr.Column():
            video_input = gr.Video(
                label="Upload Video"
                # type parameter removed for Gradio 6.x compatibility
            )
            
            num_clips = gr.Slider(
                minimum=1,
                maximum=5,
                value=3,
                step=1,
                label="Number of Clips to Generate"
            )
            
            generate_btn = gr.Button("Generate Shorts", variant="primary", size="lg")
            
            view_clips_btn = gr.Button("📁 View Existing Clips", variant="secondary", size="lg")
            
            view_segments_btn = gr.Button("📋 View Identified Segments", variant="secondary", size="lg")
            
            status = gr.Textbox(
                label="Status",
                interactive=False
            )
            
            segments_info = gr.Markdown(
                label="Segment Information",
                value=""
            )
        
        with gr.Column():
            clips_gallery = gr.Gallery(
                label="Generated Clips",
                show_label=True,
                elem_id="gallery",
                columns=2,
                rows=2,
                height="auto"
            )
    
    # Set up event handlers
    generate_btn.click(
        fn=process_video,
        inputs=[video_input, num_clips],
        outputs=[clips_gallery, status]
    )
    
    view_clips_btn.click(
        fn=list_existing_clips,
        inputs=[],
        outputs=[clips_gallery, status]
    )
    
    view_segments_btn.click(
        fn=view_identified_segments,
        inputs=[],
        outputs=[segments_info]
    )
    
    gr.Markdown("""
    ### 📝 How it works:
    1. Upload your Arabic video file
    2. Choose how many highlight clips you want (1-5)
    3. Click "Generate Shorts"
    4. The system will:
       - Extract audio from video
       - Transcribe using Arabic Whisper model
       - Analyze transcript with AI to find highlights
       - Generate short video clips
    
    ### 📁 View Existing Clips:
    - Click "📁 View Existing Clips" to see previously generated clips without rerunning the pipeline
    - Clips are stored in `clips` directory (in current folder)
    
    ### 📋 View Identified Segments:
    - Click "📋 View Identified Segments" to see which segments were identified by the AI
    - Shows timestamps and descriptions of highlight segments
    - Also displays any segments that failed to create clips (with error messages)
    
    ### ⚙️ Technical Details:
    - **ASR Model**: Whisper-small + LoRA (Arabic Egyptian dialect)
    - **AI Analysis**: OpenRouter API (kwaipilot/kat-coder-pro:free)
    - **Video Processing**: MoviePy
    """)

if __name__ == "__main__":
    # Create clips directory in current working directory (Gradio can access this)
    clips_dir = os.path.abspath("clips")
    os.makedirs(clips_dir, exist_ok=True)
    
    # Also allow /tmp/clips as fallback (for any existing clips)
    import tempfile
    temp_clips_dir = "/tmp/clips"
    
    # Launch Gradio app with allowed paths
    # Clips are saved in "clips" directory in current working directory
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        allowed_paths=[clips_dir, temp_clips_dir]  # Allow both directories
    )

