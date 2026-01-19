# 🎬 Video Generation System - Quick Reference

## 5-Minute Quick Start

### 1. Install Ollama
```bash
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull llama3.1:8b
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run API Server
```bash
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Start API
python -m src.api.server
```

### 4. Generate Script
```bash
curl -X POST http://localhost:8000/generate-script \
  -H "Content-Type: application/json" \
  -d '{"topic": "Understanding Bitcoin", "duration": 180}'
```

Done! ✅

---

## Project Structure Overview

```
vidgen/
├── src/
│   ├── layers/           # Core generation layers
│   │   ├── script_generator.py    # Ollama + LLM
│   │   ├── voice_generator.py     # Coqui TTS
│   │   ├── visual_generator.py    # Stock + AI visuals
│   │   └── video_assembler.py     # FFmpeg assembly
│   ├── api/              # REST API
│   │   ├── server.py     # FastAPI endpoints
│   │   ├── client.py     # Python client
│   │   └── models.py     # Request/response models
│   ├── utils/            # Utilities
│   │   ├── config.py     # Configuration
│   │   ├── logger.py     # Logging
│   │   └── models.py     # Data models
│   └── pipeline.py       # Orchestration
├── docs/                 # Documentation
├── examples/             # Example code
├── main.py              # CLI entry
├── Dockerfile           # Docker image
└── docker-compose.yml   # Multi-service setup
```

---

## Component Summary

| Component | Purpose | Tech | Free? |
|-----------|---------|------|-------|
| **Script Layer** | Generate narratives | Ollama LLM | ✅ Yes |
| **Voice Layer** | Text-to-speech | Coqui TTS | ✅ Yes |
| **Visuals Layer** | Images & videos | Stock APIs + SD | ✅ Yes (mostly) |
| **Assembly Layer** | Video composition | FFmpeg | ✅ Yes |
| **API Server** | REST interface | FastAPI | ✅ Yes |

---

## Key Files Reference

### Configuration
- `.env` - Environment variables
- `config.py` - Application config
- `examples/config.json` - Example config

### Scripts
- `main.py` - CLI entry point
- `setup_ollama.sh` - Ollama installer
- `quickstart.sh` - Quick setup

### API
- `src/api/server.py` - FastAPI server
- `src/api/client.py` - Python client
- `docs/API.md` - API documentation

### Examples
- `examples/generate_script.py` - Script generation
- `examples/api_client_example.py` - Client usage

---

## Common Commands

```bash
# Setup
bash setup_ollama.sh          # Install Ollama
pip install -r requirements.txt  # Install Python deps

# Run
python main.py --topic "Your Topic"           # Generate video
python -m src.api.server                      # Start API
python examples/generate_script.py            # Example script gen
python examples/api_client_example.py         # Example API usage

# Docker
docker-compose up            # All services
docker-compose down          # Stop services

# Development
python -m pytest             # Run tests (when available)
black src/                   # Format code
flake8 src/                  # Lint code
```

---

## API Endpoints Summary

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/health` | Check system status |
| POST | `/generate-script` | Generate script |
| POST | `/generate-video` | Generate full video |
| GET | `/status/{id}` | Get generation status |
| GET | `/docs` | Swagger UI documentation |

---

## Request Examples

**Generate Script:**
```json
{
  "topic": "Why Money Systems Fail",
  "duration": 180,
  "template": "analytical",
  "num_segments": 5
}
```

**Response:**
```json
{
  "success": true,
  "topic": "Why Money Systems Fail",
  "title": "Understanding Why Money Systems Fail",
  "segments": [
    {
      "index": 0,
      "text": "Did you know that...",
      "duration": 35.2,
      "type": "hook"
    }
  ]
}
```

---

## Troubleshooting Quick Fixes

| Problem | Fix |
|---------|-----|
| Ollama not found | `curl https://ollama.ai/install.sh \| sh` |
| FFmpeg not found | `brew install ffmpeg` |
| Out of memory | Use smaller model: `ollama pull phi-3` |
| Slow generation | Disable AI visuals: `use_ai_visuals=False` |
| API won't start | Check Ollama: `curl http://localhost:11434/api/tags` |

---

## Configuration Tweaks

**For Speed:**
```env
OLLAMA_MODEL=phi-3              # Lightweight
TTS_MODEL=tts_models/en/ljspeech/tacotron2
VIDEO_RESOLUTION=1280x720      # Lower resolution
VIDEO_FPS=12                    # Lower FPS
```

**For Quality:**
```env
OLLAMA_MODEL=llama3.1:8b       # Best quality
VIDEO_RESOLUTION=1920x1080    # Full HD
VIDEO_FPS=24                   # Standard
VIDEO_BITRATE=8000k            # Higher bitrate
```

**For GPU (NVIDIA):**
```env
TTS_DEVICE=cuda
```

---

## Output Structure

Each video generation creates:
```
output/
└── 20240115_120000/
    ├── script.json           # Generated script
    ├── audio/
    │   ├── segment_000.wav   # Voice segments
    │   └── manifest.json     # Audio metadata
    ├── visuals/
    │   ├── *.png             # Generated/stock images
    │   └── manifest.json     # Visual metadata
    ├── final_video.mp4       # Final output
    └── project.json          # Complete metadata
```

---

## Performance Benchmarks

| Task | Duration | Hardware |
|------|----------|----------|
| Script (5 segments) | 30-60s | CPU (Mistral) |
| Voice (180s total) | 2-5min | CPU (TTS) |
| Visuals | 1-2min | CPU (Stock) |
| Assembly | 1-3min | CPU (FFmpeg) |
| **TOTAL** | **5-15min** | **CPU** |

With GPU: ~40% faster

---

## Development

### Adding Custom Templates

Edit `src/layers/script_generator.py`:
```python
SYSTEM_PROMPTS = {
    "your_style": "Your custom prompt..."
}
```

### Adding Custom Effects

Edit `src/layers/video_assembler.py`:
```python
def add_custom_effect(self, input_path, output_path):
    # Your FFmpeg filters
```

### Custom Visuals

Edit `src/layers/visual_generator.py`:
```python
def _create_prompt(self, text, scene_type):
    # Your image generation prompts
```

---

## Links

- **Repository**: https://github.com/yourusername/vidgen
- **Ollama**: https://ollama.ai
- **FastAPI**: https://fastapi.tiangolo.com
- **FFmpeg**: https://ffmpeg.org
- **Docker**: https://docker.com

---

## Support

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Docs**: [README.md](../README.md), [SETUP.md](SETUP.md), [API.md](API.md)

---

**Last Updated**: January 2026
**Version**: 0.1.0
