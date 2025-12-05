# Arabic Speech Recognition with Whisper + LoRA

This project uses a fine-tuned Whisper model with LoRA (Low-Rank Adaptation) for Arabic speech recognition, specifically optimized for Egyptian Arabic.

## ✅ Quick Start (Already Set Up!)

Since the environment is already configured, you can start immediately:

### Option 1: Run Python Script Directly (Easiest - Recommended for Cursor)

```bash
# 1. Navigate to the project directory
cd /Users/kareemyasser/Downloads/Graduation

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Run the script with your audio file
python transcribe.py audio.mp3

# Or specify a different audio file
python transcribe.py /path/to/your/audio.wav

# Or specify custom output file
python transcribe.py audio.mp3 -o my_transcription.srt
```

**In Cursor:**
- Open the terminal in Cursor (View → Terminal)
- Run the commands above
- The script will automatically:
  - Detect GPU/CPU
  - Load the model
  - Transcribe your audio
  - Generate the SRT file

### Option 2: Run via Jupyter Notebook

```bash
# 1. Navigate to the project directory
cd /Users/kareemyasser/Downloads/Graduation

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Launch Jupyter Notebook
jupyter notebook
```

**Then:**
1. Open `our_model.ipynb` in your browser
2. Select kernel: **"Python (our_model_env)"** from the kernel dropdown menu
3. Update `audio_path` in Cell 3 to point to your audio file (or use `audio.mp3` if it's in the same folder)
4. Run all cells (Cell → Run All, or press Shift+Enter to run each cell)

### Option 2: Run via Command Line

```bash
# 1. Navigate to the project directory
cd /Users/kareemyasser/Downloads/Graduation

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Execute the notebook
jupyter nbconvert --to notebook --execute our_model.ipynb --output our_model_executed.ipynb
```

The SRT file will be saved as `transcription.srt` in the same directory.

## 🐍 Python Script Usage

The `transcribe.py` script can be run directly from the command line or Cursor:

### Basic Usage
```bash
# Activate environment
source venv/bin/activate

# Transcribe audio.mp3 (default)
python transcribe.py

# Transcribe a specific file
python transcribe.py my_audio.wav

# Specify output file
python transcribe.py audio.mp3 -o output.srt
```

### Command Line Options
```bash
python transcribe.py [audio_file] [options]

Arguments:
  audio_file              Path to audio file (default: audio.mp3)
  
Options:
  -o, --output FILE      Output SRT file name (default: transcription.srt)
  --base-model MODEL     Base Whisper model (default: openai/whisper-small)
  --lora-model MODEL     LoRA model (default: AzzamAhmed/whisper-arabic-egyptian-peft-42-improved-V2)
  -h, --help             Show help message
```

### Examples
```bash
# Basic usage
python transcribe.py audio.mp3

# Different audio file
python transcribe.py /path/to/recording.m4a

# Custom output name
python transcribe.py audio.mp3 -o my_subtitles.srt

# Help
python transcribe.py --help
```

## 📝 Step-by-Step Guide

### 1. Activate Virtual Environment

```bash
cd /Users/kareemyasser/Downloads/Graduation
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### 2. Launch Jupyter Notebook

```bash
jupyter notebook
```

This will open Jupyter in your default web browser.

### 3. Open the Notebook

- Click on `our_model.ipynb` in the file browser
- **Important**: Select the kernel **"Python (our_model_env)"** from the kernel dropdown (top right)

### 4. Prepare Your Audio File

- Place your audio file (MP3, WAV, M4A, FLAC) in the project directory, OR
- Update the `audio_path` variable in Cell 3 with the full path to your audio file

Example:
```python
audio_path = "audio.mp3"  # If file is in same directory
# OR
audio_path = "/path/to/your/audio/file.wav"  # Full path
```

### 5. Run the Notebook

- **Run All Cells**: Go to `Cell` → `Run All`
- **Or run individually**: Press `Shift+Enter` in each cell

### 6. Get Your Results

After execution completes:
- The transcription result will be displayed in Cell 4
- The SRT file will be saved as `transcription.srt` in the project directory
- Cell 6 will verify and show a preview of the SRT file

## 📁 Project Structure

```
Graduation/
├── our_model.ipynb          # Main notebook
├── audio.mp3                 # Your audio file (add your own)
├── transcription.srt         # Generated output (created after running)
├── requirements.txt          # Python dependencies
├── setup.sh                  # Setup script (already executed)
├── README.md                 # This file
└── venv/                     # Virtual environment (already created)
```

## 🎤 Model Information

- **Base Model**: `openai/whisper-small`
- **LoRA Model**: `AzzamAhmed/whisper-arabic-egyptian-peft-42-improved-V2`
- **Language**: Arabic (Egyptian dialect)
- **Output Format**: SRT subtitle file with word-level timestamps

## 📊 Output Format

The notebook generates a `transcription.srt` file with:
- Word-level timestamps
- Grouped into subtitle segments (max 8 words or 4 seconds per segment)
- SRT format compatible with video players (VLC, YouTube, etc.)

Example output:
```
1
00:00:00,000 --> 00:00:02,360
قعد القصص اللي بتبين خيانة أكسدنا دي بقى

2
00:00:02,360 --> 00:00:05,520
هي أحد الروايات عن وفاة الملك المصري مين
```

## 🔧 Troubleshooting

### Issue: Kernel not found
**Solution**: Make sure you've activated the virtual environment and selected the correct kernel:
```bash
source venv/bin/activate
python -m ipykernel install --user --name=our_model_env --display-name "Python (our_model_env)"
```

### Issue: Audio file not found
**Solution**: 
- Check that the file path is correct
- Use absolute path if relative path doesn't work
- Make sure the file is in a supported format (MP3, WAV, M4A, FLAC)

### Issue: Model download is slow
**Solution**: The model downloads automatically on first run (~1GB). This is normal and only happens once.

### Issue: Out of memory
**Solution**: 
- Close other applications
- Use a smaller base model (change `base_model` to `"openai/whisper-tiny"` or `"openai/whisper-base"`)
- Process shorter audio files

## 📦 Dependencies

Main packages (already installed):
- `transformers` - Hugging Face transformers library
- `accelerate` - Model acceleration
- `peft` - Parameter-Efficient Fine-Tuning
- `librosa` - Audio processing
- `soundfile` - Audio file I/O
- `torch` - PyTorch
- `jupyter` - Jupyter Notebook

See `requirements.txt` for the complete list.

## 💡 Tips

1. **First Run**: The model will download automatically (~1GB). Be patient!
2. **GPU vs CPU**: GPU is faster but CPU works fine (just slower)
3. **Long Audio**: The notebook handles long audio files by chunking them automatically
4. **Multiple Files**: You can run the notebook multiple times with different audio files

## 🆘 Need Help?

If you encounter any issues:
1. Make sure the virtual environment is activated
2. Verify all dependencies are installed: `pip list | grep transformers`
3. Check that the audio file exists and is accessible
4. Review the error messages in the notebook output
