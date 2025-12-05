# 🎬 Video Summarizer - Arabic Edition

AI-powered video summarizer using Arabic Whisper ASR + OpenRouter API for intelligent highlight detection.

## ✨ Features

- 🎤 **Arabic Speech Recognition**: Fine-tuned Whisper model with LoRA for Egyptian Arabic
- 🤖 **AI-Powered Highlights**: OpenRouter API identifies meaningful video segments
- ✂️ **Automatic Clip Generation**: Creates highlight clips from identified segments
- 🌐 **Web Interface**: Gradio-based UI for easy video processing
- 📝 **SRT Subtitles**: Generates subtitle files with timestamps

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/kareemyasser1/Video-Summarizer.git
cd Video-Summarizer
```

### 2. Set Up Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure OpenRouter API

Create a `.env` file in the project root:

```bash
OPENROUTER_API_KEY=your_api_key_here
```

Or set it as an environment variable:

```bash
export OPENROUTER_API_KEY=your_api_key_here
```

### 4. Run the Application

#### Option A: Web UI (Recommended)

```bash
python ui.py
```

Then open the URL shown in the terminal (usually `http://127.0.0.1:7860`)

#### Option B: Command Line

```bash
python video_summarizer.py --video your_video.mp4 --num-clips 3
```

#### Option C: Google Colab

Open `Video_Summarizer_Colab.ipynb` in Google Colab and follow the instructions.

## 📁 Project Structure

```
Video-Summarizer/
├── ui.py                      # Gradio web interface
├── video_summarizer.py        # Main summarizer class
├── videoprocessing.py         # Video/audio processing utilities
├── summarize.py               # OpenRouter API integration
├── requirements.txt           # Python dependencies
├── Video_Summarizer_Colab.ipynb  # Colab notebook
├── README.md                  # Detailed documentation
└── .gitignore                 # Git ignore rules
```

## 🎯 Usage Examples

### Web UI

1. Launch: `python ui.py`
2. Upload your video file
3. Set number of clips (1-5)
4. Click "Generate Clips"
5. View and download the generated highlights

### Python API

```python
from video_summarizer import VideoSummarizer

# Initialize
summarizer = VideoSummarizer(
    api_key="your_openrouter_api_key",
    model="kwaipilot/kat-coder-pro:free"
)

# Process video
segments = summarizer.process_video(
    video_path="your_video.mp4",
    num_clips=3,
    output_dir="clips"
)

# Segments contain start/end times and descriptions
for seg in segments:
    print(f"{seg['start']}s - {seg['end']}s: {seg['text']}")
```

## 🔧 Configuration

### Models

- **Base ASR Model**: `openai/whisper-small`
- **LoRA Model**: `AzzamAhmed/whisper-arabic-egyptian-peft-42-improved-V2`
- **OpenRouter Model**: `kwaipilot/kat-coder-pro:free` (configurable)

### Environment Variables

- `OPENROUTER_API_KEY`: Your OpenRouter API key (required)
- `OPENROUTER_MODEL`: Model to use (default: `kwaipilot/kat-coder-pro:free`)

## 📦 Dependencies

See `requirements.txt` for the complete list. Main dependencies:

- `transformers` - Hugging Face transformers
- `torch` - PyTorch
- `gradio` - Web UI framework
- `moviepy` - Video processing
- `openai` - OpenRouter API client
- `librosa` - Audio processing

## 🎤 Supported Formats

- **Video**: MP4, AVI, MOV, MKV
- **Audio**: MP3, WAV, M4A, FLAC

## 🔒 Security Notes

- Never commit your `.env` file or API keys
- The `.gitignore` file excludes sensitive files
- API keys should be stored as environment variables

## 🐛 Troubleshooting

### GPU Not Detected
- The system will automatically fall back to CPU
- GPU is faster but not required

### FFmpeg Issues
- MoviePy uses bundled FFmpeg automatically
- No manual installation needed

### OpenRouter API Errors
- Verify your API key is correct
- Check your OpenRouter account balance
- Ensure the model name is correct

## 📄 License

This project is open source. Please check individual model licenses:
- Whisper models: MIT License
- LoRA model: Check Hugging Face model card

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For issues and questions, please open an issue on GitHub.

