# 🎬 Open Source Video Generation System - Getting Started

## 🎯 Quick Setup (5 Minutes)

### Step 1: Open Project in VS Code

```bash
# Open the project
code /tmp/vidgen

# Or navigate to it
cd /tmp/vidgen
code .
```

### Step 2: Install Ollama (2 minutes)

**macOS/Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:** Download from https://ollama.ai/download/windows

Then pull a model:
```bash
ollama pull llama3.1:8b
```

Verify:
```bash
ollama list
```

### Step 3: Install Python Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

### Step 4: Start Generating! (1 minute)

**Terminal 1 - Start Ollama:**
```bash
ollama serve
```

**Terminal 2 - Generate a Script:**
```bash
python main.py --topic "Understanding Bitcoin"
```

**Or start the API server:**
```bash
python -m src.api.server
```

Then visit: http://localhost:8000/docs

---

## 📖 Documentation Files

### Start Here
1. **README.md** - Complete overview
2. **DELIVERY_SUMMARY.md** - What was built
3. **docs/QUICK_REFERENCE.md** - Quick reference

### Setup & Installation
- **docs/SETUP.md** - Detailed installation guide
- **.env.example** - Configuration template

### Usage
- **docs/API.md** - REST API reference
- **examples/** - Example code
- **main.py** - CLI entry point

### Architecture
- **docs/ARCHITECTURE.md** - System design
- **src/pipeline.py** - Main orchestration

---

## 🗂️ File Guide

### Core Application Code

| File | Purpose | Lines |
|------|---------|-------|
| `src/layers/script_generator.py` | LLM-based script generation | 450+ |
| `src/layers/voice_generator.py` | Coqui TTS voice synthesis | 350+ |
| `src/layers/visual_generator.py` | Stock + AI visuals | 450+ |
| `src/layers/video_assembler.py` | FFmpeg video composition | 500+ |
| `src/api/server.py` | FastAPI REST server | 250+ |
| `src/pipeline.py` | Main orchestration | 250+ |

### Configuration & Utilities

| File | Purpose |
|------|---------|
| `src/utils/config.py` | Pydantic configuration |
| `src/utils/logger.py` | Structured logging |
| `src/utils/models.py` | Data models |
| `.env.example` | Environment template |

### Entry Points

| File | Purpose |
|------|---------|
| `main.py` | CLI: `python main.py --topic "..."` |
| `src/api/server.py` | API: `python -m src.api.server` |
| `examples/generate_script.py` | Script generation example |
| `examples/api_client_example.py` | API client example |

### Deployment

| File | Purpose |
|------|---------|
| `Dockerfile` | Docker image definition |
| `docker-compose.yml` | Multi-service setup |
| `setup_ollama.sh` | Ollama installation |
| `quickstart.sh` | Quick setup script |

### Documentation

| File | Lines | Purpose |
|------|-------|---------|
| `README.md` | 500+ | Main documentation |
| `DELIVERY_SUMMARY.md` | 300+ | Project summary |
| `docs/SETUP.md` | 400+ | Installation guide |
| `docs/API.md` | 350+ | API reference |
| `docs/ARCHITECTURE.md` | 400+ | System architecture |
| `docs/QUICK_REFERENCE.md` | 300+ | Quick reference |

---

## 🚀 Usage Examples

### 1. Command Line

```bash
# Simple usage
python main.py --topic "Why Money Systems Fail"

# With options
python main.py \
  --topic "Understanding AI" \
  --template educational \
  --duration 180

# From config file
python main.py --config examples/config.json
```

### 2. REST API

```bash
# Start server
python -m src.api.server

# In another terminal, generate script
curl -X POST http://localhost:8000/generate-script \
  -H "Content-Type: application/json" \
  -d '{"topic": "Bitcoin Explained", "duration": 180}'

# Check API docs
open http://localhost:8000/docs
```

### 3. Python Script

```python
from src.pipeline import VideoGenerationPipeline
from src.utils.models import GenerationConfig

pipeline = VideoGenerationPipeline()
config = GenerationConfig(
    topic="AI and Jobs",
    script_template="educational"
)
video_path = pipeline.generate(config)
print(f"Video saved: {video_path}")
```

### 4. Python API Client

```python
from src.api.client import VideoGenClient

client = VideoGenClient("http://localhost:8000")

# Check API health
health = client.health_check()
print(f"API Status: {health['status']}")

# Generate script
script = client.generate_script(
    topic="Climate Change",
    template="casual"
)

# Generate full video
video = client.generate_video(
    topic="Space Exploration",
    wait=True
)
print(f"Video: {video['output']}")
```

### 5. Docker

```bash
# Build and start all services
docker-compose up

# API at: http://localhost:8000
# Ollama at: http://localhost:11434
```

---

## 📊 Generated Output

Each video generation creates:

```
output/
└── 20240119_120000/
    ├── script.json           # Generated script
    ├── audio/
    │   ├── segment_000.wav   # Voice segments
    │   └── manifest.json
    ├── visuals/
    │   ├── *.png            # Generated images
    │   └── manifest.json
    ├── full_narration.wav    # Full audio
    ├── base_video.mp4        # Video composition
    ├── final_video.mp4       # Before effects
    ├── final_with_effects.mp4 # FINAL OUTPUT ✅
    └── project.json          # Metadata
```

---

## ⚙️ Configuration

Create `.env` file (copy from `.env.example`):

```env
# Ollama LLM
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:8b

# TTS Voice
TTS_MODEL=tts_models/en/ljspeech/glow-tts
TTS_DEVICE=cpu

# Video Output
VIDEO_FPS=24
VIDEO_RESOLUTION=1920x1080
VIDEO_BITRATE=5000k

# Paths
OUTPUT_DIR=./output
TEMP_DIR=./tmp
```

---

## 🔧 Troubleshooting

### Ollama Not Found
```bash
# Check if running
curl http://localhost:11434/api/tags

# Start Ollama
ollama serve
```

### FFmpeg Not Found
```bash
# macOS
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

### Out of Memory
Use lighter model:
```bash
ollama pull phi-3
# Update .env: OLLAMA_MODEL=phi-3
```

### Python Dependency Issues
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

---

## 📚 Learn More

### Documentation
- [Complete README](README.md)
- [Setup Guide](docs/SETUP.md)
- [API Reference](docs/API.md)
- [Architecture Guide](docs/ARCHITECTURE.md)
- [Quick Reference](docs/QUICK_REFERENCE.md)

### External Resources
- **Ollama Docs**: https://ollama.ai
- **FastAPI Docs**: https://fastapi.tiangolo.com
- **FFmpeg Wiki**: https://trac.ffmpeg.org
- **Coqui TTS**: https://github.com/coqui-ai/TTS

---

## 🎓 What You'll Learn

This project demonstrates:
- ✅ Building microservices with Python
- ✅ Integrating with LLMs (Ollama)
- ✅ Text-to-speech synthesis
- ✅ Video processing with FFmpeg
- ✅ REST API design with FastAPI
- ✅ Docker containerization
- ✅ Professional Python practices

---

## 📝 Project Status

- ✅ Core 4 layers implemented
- ✅ REST API working
- ✅ CLI interface ready
- ✅ Comprehensive documentation
- ✅ Docker support included
- ✅ Examples provided
- ✅ Error handling implemented
- ✅ Logging configured

---

## 🎉 Next Steps

1. **Install Ollama** - `curl -fsSL https://ollama.ai/install.sh | sh`
2. **Install Dependencies** - `pip install -r requirements.txt`
3. **Run First Video** - `python main.py --topic "Your Topic"`
4. **Explore API** - `python -m src.api.server`
5. **Read Docs** - Start with [README.md](README.md)

---

## ❓ FAQ

**Q: Does this cost anything?**  
A: No! Everything is free (open source + local inference)

**Q: Can I use on cloud?**  
A: Yes! Docker support is included

**Q: How long to generate a video?**  
A: 5-15 minutes depending on duration and CPU

**Q: Can I customize scripts?**  
A: Yes! Edit templates in `src/layers/script_generator.py`

**Q: Is GPU needed?**  
A: No, but it speeds things up 2-3x

---

**Ready to generate videos? Start with:**
```bash
python main.py --topic "Understanding Bitcoin"
```

Happy video generation! 🎬
