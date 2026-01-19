# Complete Video Generation Setup Guide

## Video: Why Most Money Systems Fail

This guide walks you through generating the complete video from your Quiet Alpha script.

---

## 📋 Prerequisites

Before generating the video, ensure you have:

1. **Ollama** - Local LLM for script generation
2. **FFmpeg** - Video assembly
3. **Python 3.9+** - Runtime
4. **Required Python packages** - See `requirements.txt`

---

## 🚀 Setup Steps

### Step 1: Install Ollama

**macOS (using official installer):**
```bash
# Download and install from official source
# Visit: https://ollama.ai/download/mac
# Or use the direct installer
curl -L https://ollama.ai/download/ollama-darwin.zip -o ollama.zip
unzip ollama.zip
sudo mv Ollama.app /Applications/
```

Then verify:
```bash
ollama --version
```

### Step 2: Install FFmpeg

**macOS:**
```bash
# Using installer or from source
brew install ffmpeg
# If brew not available, use: sudo port install ffmpeg
```

### Step 3: Pull Ollama Model

Once Ollama is running:
```bash
ollama pull llama3.1:8b
# Or try: ollama pull mistral (smaller, faster)
```

Verify:
```bash
ollama list
```

### Step 4: Install Python Dependencies

```bash
cd /tmp/vidgen
pip install -r requirements.txt
```

---

## ▶️ Generate the Video

### Method 1: Using the Main Script

**Terminal 1 - Start Ollama server:**
```bash
ollama serve
```

**Terminal 2 - Generate video:**
```bash
cd /tmp/vidgen
python generate_money_systems_video.py
```

### Method 2: Using Python API

```bash
python main.py --topic "Why Most Money Systems Fail (Even When They Work at First)" \
  --template analytical \
  --voice-style calm
```

### Method 3: Using REST API

**Terminal 1 - Start Ollama:**
```bash
ollama serve
```

**Terminal 2 - Start API server:**
```bash
cd /tmp/vidgen
python -m src.api.server
```

**Terminal 3 - Send generation request:**
```bash
python examples/api_client_example.py
```

---

## 📊 What Gets Generated

When you run the generation script, you'll get:

```
output/
├── 20250119_HHMMSS/          # Session folder with timestamp
│   ├── script.json            # Generated script with segments & timing
│   ├── voice/                 # Audio files
│   │   ├── segment_001.mp3
│   │   ├── segment_002.mp3
│   │   └── ...
│   ├── visuals/               # Visual clips
│   │   ├── bg_001.mp4
│   │   ├── overlay_001.png
│   │   └── ...
│   ├── project.json           # Complete video project config
│   └── output_video.mp4       # 📹 FINAL VIDEO FILE
```

---

## 🎬 Video Details

**Final Output:** `output_video.mp4`

- **Duration:** ~10-12 minutes
- **Resolution:** 1920x1080 (FHD)
- **Frame Rate:** 30 fps
- **Audio:** Coqui TTS (calm voice style)
- **Visuals:** Stock footage + AI-generated images
- **Template:** Analytical (calm, surgical tone)

---

## 🔧 Configuration Options

The video is generated with these settings:

```json
{
  "topic": "Why Most Money Systems Fail (Even When They Work at First)",
  "script_template": "analytical",
  "duration": 600,
  "num_segments": 8,
  "voice_style": "calm",
  "visual_style": "abstract",
  "use_ai_visuals": true,
  "use_stock_videos": true
}
```

---

## 📝 Script Structure

The video follows your detailed 8-section structure:

1. **INTRO** (0-7s) - Pattern break hook
2. **SETUP** (7-35s) - The illusion of early success
3. **CORE CLAIM** (35-60s) - Three main points
4. **SECTION 1** (1:00-3:00) - Early success as a trap
5. **SECTION 2** (3:00-5:00) - Scale is the killer
6. **SECTION 3** (5:00-6:45) - Risk of Ruin hidden variable
7. **SECTION 4** (6:45-8:30) - Where people go wrong
8. **SECTION 5** (8:30-9:45) - The one rule that matters
9. **CLOSING** (9:45-10:30) - Reframe the game
10. **EXIT HOOK** (Last 15s) - Call to action

---

## ✅ Post-Generation Steps

After the video is generated:

1. **Review**: Watch the output video in a media player
2. **Edit** (optional):
   - Adjust segment timings if needed
   - Add chapter markers
   - Enhance audio/visuals
3. **Export**: Re-encode if needed for specific platform requirements
4. **Upload**: Publish to your channel

---

## 🐛 Troubleshooting

### "Ollama not found"
- Ensure Ollama is properly installed and in your PATH
- Verify with: `ollama --version`
- Restart terminal after installation

### "Model not found"
- Pull the model: `ollama pull llama3.1:8b`
- Check available models: `ollama list`

### "FFmpeg not found"
- Install FFmpeg: `brew install ffmpeg` (macOS)
- Verify: `ffmpeg -version`

### "Out of memory"
- Use a smaller Ollama model: `ollama pull mistral`
- Reduce visual resolution in config

### "Slow generation"
- CPU-based inference takes time (10-30 min typical)
- Consider using GPU if available
- Reduce `num_segments` or `duration` for testing

---

## 📚 Additional Resources

- Full setup guide: See [docs/SETUP.md](docs/SETUP.md)
- API documentation: See [docs/API.md](docs/API.md)
- Architecture details: See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---

## 🎯 Next Steps

Once the video is generated and you're happy with it:

1. **Add Subtitles** (optional): Use the script segments as a basis
2. **Upload**: Post to YouTube, etc.
3. **Monetize**: Enable ads if applicable
4. **Promote**: Share with your audience

Your video is now ready for the "Quiet Alpha" channel! 🎬
