# 🎬 Open Source Video Generation System

A complete, **free and open-source** video generation pipeline that converts topics into finished videos without any subscriptions or credits.

```
Topic → Script (Ollama) → Voice (Coqui TTS) → Visuals (Stock + AI) → Video (FFmpeg)
```

## ✨ Features

- **100% Free**: No API costs, subscriptions, or credits required
- **Local LLM**: Use Ollama (llama3.1, mistral, phi-3) for script generation
- **Free TTS**: Coqui TTS for natural-sounding narration
- **Multiple Visuals**: Stock videos + AI-generated images
- **Professional Assembly**: FFmpeg for video composition
- **REST API**: Easy integration with FastAPI
- **CLI & Library**: Use as command-line tool or Python library
- **Docker Support**: Simple containerized deployment

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                  Video Generation System                     │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  Layer 1: Script Generation (Ollama LLM)                     │
│  ├─ Analytical, Casual, Educational templates               │
│  ├─ Structured prompt engineering                           │
│  └─ Output: Segmented script with timing                    │
│                                                               │
│  Layer 2: Voice Generation (Coqui TTS)                       │
│  ├─ Local text-to-speech                                    │
│  ├─ Paragraph-by-paragraph generation                       │
│  └─ Silence padding for pacing                             │
│                                                               │
│  Layer 3: Visual Generation                                  │
│  ├─ Stock videos (Pexels, Pixabay, Mixkit)                 │
│  ├─ AI images (Stable Diffusion via API)                    │
│  └─ Text overlays with emphasis                             │
│                                                               │
│  Layer 4: Video Assembly (FFmpeg)                            │
│  ├─ Clip composition                                         │
│  ├─ Audio synchronization                                   │
│  └─ Effects (fade, zoom, transitions)                       │
│                                                               │
│  REST API (FastAPI)                                          │
│  └─ POST /generate-script, /generate-video                  │
│     GET  /health, /status/{session_id}                      │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

## 📋 Prerequisites

- **Python**: 3.9+
- **FFmpeg**: For video assembly
- **Ollama**: For LLM-based script generation
- **Optional**: CUDA/GPU for faster inference

## 🚀 Installation

### Option 1: Local Setup

#### 1. Install Ollama

**macOS/Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Visit [ollama.ai](https://ollama.ai/download/windows)

#### 2. Pull Models

```bash
# Choose one or more models
ollama pull llama3.1:8b    # Recommended: 8GB, good quality
ollama pull mistral         # 7B, fast
ollama pull phi-3          # 3.8B, lightweight
```

#### 3. Install System Dependencies

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# Fedora
sudo dnf install ffmpeg
```

#### 4. Clone and Setup Project

```bash
git clone https://github.com/yourusername/vidgen
cd vidgen

# Install Python dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Edit .env with your configuration
nano .env
```

### Option 2: Docker (Recommended)

```bash
# Build and run with docker-compose
docker-compose up

# This will start:
# - Ollama server on :11434
# - API server on :8000
```

## 💻 Usage

### 1. REST API

#### Start API Server

```bash
# Local
python -m src.api.server

# Docker
docker-compose up api
```

Server runs on `http://localhost:8000`

#### API Endpoints

**Health Check:**
```bash
curl http://localhost:8000/health
```

**Generate Script:**
```bash
curl -X POST http://localhost:8000/generate-script \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Why Money Systems Fail",
    "duration": 180,
    "template": "analytical",
    "num_segments": 5
  }'
```

**Generate Full Video (Background):**
```bash
curl -X POST http://localhost:8000/generate-video \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Understanding Bitcoin",
    "duration": 180,
    "template": "educational"
  }'
```

**Check Status:**
```bash
curl http://localhost:8000/status/{session_id}
```

#### Interactive API Documentation

Visit `http://localhost:8000/docs` for Swagger UI

### 2. Python Client

```python
from src.api.client import VideoGenClient

# Create client
client = VideoGenClient("http://localhost:8000")

# Generate script
script = client.generate_script(
    topic="Why Money Systems Fail",
    duration=180,
    template="analytical",
    num_segments=5
)

print(f"Title: {script['title']}")
print(f"Segments: {len(script['segments'])}")

# Generate full video
result = client.generate_video(
    topic="Understanding Bitcoin",
    wait=True  # Wait for completion
)
```

### 3. Command Line

```bash
# Generate video from topic
python main.py --topic "Your Topic Here"

# With options
python main.py \
  --topic "Why Money Systems Fail" \
  --template analytical \
  --output ./my_video.mp4

# From config file
python main.py --config examples/config.json
```

### 4. Python Library

```python
from src.pipeline import VideoGenerationPipeline
from src.utils.models import GenerationConfig

# Create pipeline
pipeline = VideoGenerationPipeline()

# Configure generation
config = GenerationConfig(
    topic="Understanding AI",
    script_template="educational",
    voice_style="calm",
    visual_style="abstract",
    use_ai_visuals=True,
    use_stock_videos=True
)

# Generate video
output_video = pipeline.generate(config)
print(f"Video saved to: {output_video}")
```

## 📁 Project Structure

```
vidgen/
├── src/
│   ├── layers/
│   │   ├── script_generator.py      # Ollama LLM integration
│   │   ├── voice_generator.py       # Coqui TTS integration
│   │   ├── visual_generator.py      # Stock + AI visuals
│   │   └── video_assembler.py       # FFmpeg assembly
│   ├── api/
│   │   ├── server.py               # FastAPI server
│   │   ├── client.py               # Python client
│   │   └── models.py               # Pydantic models
│   ├── utils/
│   │   ├── config.py               # Configuration
│   │   ├── logger.py               # Logging setup
│   │   └── models.py               # Data models
│   ├── pipeline.py                  # Main orchestration
│   └── __init__.py
├── config/                          # Configuration templates
├── templates/                       # Script templates
├── examples/                        # Example configs
├── main.py                          # CLI entry point
├── requirements.txt                 # Python dependencies
├── Dockerfile                       # Docker configuration
├── docker-compose.yml              # Multi-service setup
├── setup_ollama.sh                 # Ollama installation
├── quickstart.sh                   # Quick start script
└── README.md
```

## ⚙️ Configuration

### Environment Variables

Create `.env` file:

```env
# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:8b

# TTS
TTS_MODEL=tts_models/en/ljspeech/glow-tts

# Video Output
VIDEO_FPS=24
VIDEO_RESOLUTION=1920x1080
OUTPUT_DIR=./output
TEMP_DIR=./tmp

# Stable Diffusion (optional)
SD_ENABLED=false
SD_URL=http://localhost:7860

# API Keys (optional)
PEXELS_API_KEY=your_key_here
```

### Script Templates

Customize templates in `templates/` directory:

- **Analytical**: First-principles, calm, educational
- **Casual**: Conversational, engaging, relatable
- **Educational**: Structured, step-by-step learning

## 🎨 Customization

### Custom Script Templates

Edit `src/layers/script_generator.py`:

```python
SYSTEM_PROMPTS = {
    "your_style": """Your custom prompt here..."""
}
```

### Custom Visuals Strategy

Modify `src/layers/visual_generator.py`:

```python
def _create_prompt(self, text: str, scene_type: str) -> str:
    # Customize image generation prompts
    return f"Your custom prompt for {text}"
```

### Custom Video Effects

Extend `src/layers/video_assembler.py`:

```python
def add_custom_effect(self, input_path, output_path):
    # Add your FFmpeg filter
    filter_str = "your_filter_here"
    # ...
```

## 📊 Example Output

Topic: "Why Money Systems Fail"

**Generated Script:**
```
[HOOK]
Did you know that most money systems are built on the assumption of infinite growth?

[EXPLANATION]
Yet we live on a finite planet. This fundamental contradiction...

[EVIDENCE]
Historical data shows that every fiat currency eventually...

[SOLUTION]
Understanding this allows us to build better systems...

[CTA]
Now you understand the structural issues with money.
```

**Video Output:**
- Duration: ~3 minutes
- Format: MP4 (1920x1080, 24fps)
- Audio: Natural narration with silence padding
- Visuals: Stock + text overlays
- File Size: ~50-150MB

## 🔧 Troubleshooting

### Ollama Not Connected

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Start Ollama
ollama serve

# Verify model is pulled
ollama list
```

### FFmpeg Not Found

```bash
# Verify FFmpeg installation
ffmpeg -version

# Update PATH or .env
FFMPEG_PATH=/usr/local/bin/ffmpeg
FFPROBE_PATH=/usr/local/bin/ffprobe
```

### Out of Memory

- Reduce video resolution in `.env`
- Use smaller LLM model (phi-3 instead of llama3.1)
- Reduce number of segments
- Use GPU with CUDA support

### Slow Generation

- Use smaller model: `mistral` or `phi-3`
- Reduce TTS quality settings
- Disable AI visuals: `use_ai_visuals=False`
- Use GPU acceleration

## 🤝 Contributing

Contributions welcome!

```bash
# Fork and clone
git clone https://github.com/yourusername/vidgen
cd vidgen

# Create feature branch
git checkout -b feature/amazing-feature

# Commit and push
git push origin feature/amazing-feature

# Open pull request
```

## 📝 API Reference

### POST /generate-script

**Request:**
```json
{
  "topic": "string (5-200 chars)",
  "duration": "int (30-600 seconds)",
  "template": "analytical|casual|educational",
  "num_segments": "int (3-10)"
}
```

**Response:**
```json
{
  "success": true,
  "topic": "string",
  "title": "string",
  "description": "string",
  "total_duration": 180.5,
  "segments": [
    {
      "index": 0,
      "text": "string",
      "duration": 30.0,
      "type": "hook|explanation|evidence|cta",
      "emphasis_text": ["string"],
      "tags": ["string"]
    }
  ],
  "script_text": "string"
}
```

### POST /generate-video

**Request:** (same as /generate-script)

**Response:**
```json
{
  "session_id": "uuid",
  "status": "processing",
  "message": "string"
}
```

### GET /status/{session_id}

**Response:**
```json
{
  "status": "processing|completed|failed",
  "topic": "string",
  "progress": 0-100,
  "output": "path/to/video.mp4",
  "error": "error message if failed"
}
```

## 📜 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- **Ollama**: Local LLM inference
- **Coqui TTS**: Free text-to-speech
- **Stable Diffusion**: Open-source image generation
- **FFmpeg**: Powerful multimedia framework
- **Pexels/Pixabay**: Free stock video sources

## 📞 Support

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Documentation**: See [docs/](docs/) folder
- **Examples**: See [examples/](examples/) folder

## 🗓️ Roadmap

- [ ] Live streaming support
- [ ] Multi-language scripts
- [ ] Advanced audio mixing
- [ ] Custom branding/watermarks
- [ ] Batch processing
- [ ] Web UI
- [ ] Mobile app
- [ ] Community templates

---

**Built with ❤️ for creators and developers**
