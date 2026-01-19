# 🚀 Installation & Setup Guide

## Prerequisites Checklist

- [ ] Python 3.9 or higher
- [ ] Ollama installed or Docker available
- [ ] FFmpeg installed
- [ ] Git (for cloning)
- [ ] ~5GB disk space for models

## Step-by-Step Installation

### 1. Install Ollama

#### macOS
```bash
# Using official installer
curl -fsSL https://ollama.ai/install.sh | sh

# Or via Homebrew
brew install ollama
```

#### Linux (Ubuntu/Debian)
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

#### Windows
Download installer from: https://ollama.ai/download/windows

#### Docker
```bash
docker run -d --name ollama -p 11434:11434 ollama/ollama
```

### 2. Pull LLM Model

```bash
# Pull recommended model (8GB)
ollama pull llama3.1:8b

# Or lightweight alternative
ollama pull mistral

# Or very lightweight
ollama pull phi-3
```

Verify installation:
```bash
ollama list
```

### 3. Install System Dependencies

#### macOS
```bash
brew install ffmpeg
```

#### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

#### Fedora
```bash
sudo dnf install ffmpeg
```

#### Windows
Download from: https://ffmpeg.org/download.html

### 4. Clone Repository

```bash
git clone https://github.com/yourusername/vidgen
cd vidgen
```

### 5. Setup Python Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate
source venv/bin/activate      # macOS/Linux
# or
venv\Scripts\activate         # Windows
```

### 6. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note**: First TTS model download may take a few minutes (~500MB)

### 7. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit configuration (optional)
nano .env  # macOS/Linux
# or
notepad .env  # Windows
```

Default configuration works out-of-the-box for local development.

## Verification

### Check Each Component

```bash
# 1. Python
python3 --version  # Should be 3.9+

# 2. FFmpeg
ffmpeg -version

# 3. Ollama
ollama list  # Should show pulled models

# 4. Project
python -c "from src.layers.script_generator import ScriptGenerator; print('✓')"
```

### Run Tests

```bash
# Script generation
python examples/generate_script.py

# API server (requires Ollama running)
python -m src.api.server
```

## Running the System

### Option 1: Command Line

```bash
# Start Ollama (if not running as service)
ollama serve  # In one terminal

# Generate video
python main.py --topic "Your Topic Here"

# With options
python main.py --topic "Why AI Matters" --template educational
```

### Option 2: REST API

```bash
# Terminal 1: Start Ollama
ollama serve

# Terminal 2: Start API Server
python -m src.api.server
# Server will be at http://localhost:8000

# Terminal 3: Use client
python examples/api_client_example.py

# Or curl
curl -X POST http://localhost:8000/generate-script \
  -H "Content-Type: application/json" \
  -d '{"topic": "Understanding Bitcoin", "duration": 180}'
```

### Option 3: Docker Compose (Easiest)

```bash
# Build and start all services
docker-compose up

# API will be at http://localhost:8000
# Ollama at http://localhost:11434
```

## Troubleshooting

### Issue: Ollama Connection Refused

**Symptoms:**
```
Error: Cannot connect to Ollama at http://localhost:11434
```

**Solution:**
```bash
# Check if Ollama is running
ollama serve

# Or run with explicit host
OLLAMA_HOST=0.0.0.0:11434 ollama serve

# Verify connection
curl http://localhost:11434/api/tags
```

### Issue: FFmpeg Not Found

**Symptoms:**
```
FileNotFoundError: ffmpeg not found
```

**Solution:**
```bash
# Reinstall FFmpeg
brew install ffmpeg  # macOS
sudo apt install ffmpeg  # Linux

# Update PATH in .env
FFMPEG_PATH=/usr/bin/ffmpeg
FFPROBE_PATH=/usr/bin/ffprobe
```

### Issue: Out of Memory

**Symptoms:**
```
RuntimeError: CUDA out of memory
```

**Solution:**

Option 1: Use smaller model
```bash
# Switch to phi-3 instead of llama3.1
ollama pull phi-3
# Update .env
OLLAMA_MODEL=phi-3
```

Option 2: Reduce video resolution
```env
VIDEO_RESOLUTION=1280x720  # Instead of 1920x1080
VIDEO_FPS=12              # Instead of 24
```

Option 3: Use CPU instead of GPU
```env
TTS_DEVICE=cpu
```

### Issue: Slow Generation

**Causes & Solutions:**

1. **Using large model on CPU**
   ```bash
   # Switch to lightweight model
   ollama pull phi-3
   ```

2. **Generating AI visuals (slow)**
   ```python
   config = GenerationConfig(
       use_ai_visuals=False,  # Disable AI image generation
       use_stock_videos=True
   )
   ```

3. **High resolution**
   ```env
   VIDEO_RESOLUTION=1280x720
   VIDEO_FPS=12
   ```

### Issue: TTS Errors

**Symptoms:**
```
RuntimeError: Model download failed
```

**Solution:**
```bash
# Force download specific model
python -c "from TTS.api import TTS; TTS(model_name='tts_models/en/ljspeech/glow-tts', gpu=False)"

# Or specify cache directory
mkdir -p ~/.cache/TTS_HOME
export TTS_HOME=~/.cache/TTS_HOME
```

## Advanced Configuration

### Using GPU Acceleration

#### CUDA (NVIDIA)

```bash
# Install CUDA 11.8+ and cuDNN

# Update .env
TTS_DEVICE=cuda
```

#### Metal (Apple Silicon)

```env
TTS_DEVICE=cpu  # Metal not fully supported yet
```

### Custom Models

```bash
# Pull additional models
ollama pull neural-chat
ollama pull orca-mini

# Update .env to use
OLLAMA_MODEL=neural-chat
```

### High-Quality Video Output

```env
VIDEO_RESOLUTION=2560x1440
VIDEO_FPS=30
VIDEO_BITRATE=10000k  # 10 Mbps
```

## Docker Setup

### Build Custom Image

```bash
# With custom Ollama model
docker build -t vidgen:latest \
  --build-arg OLLAMA_MODEL=mistral \
  -f Dockerfile .
```

### Run with GPU Support

```bash
docker run --gpus all \
  -p 8000:8000 \
  -p 11434:11434 \
  vidgen:latest
```

## Performance Benchmarks

| Component | Time | Hardware |
|-----------|------|----------|
| Script Generation | 30-60s | CPU (Mistral) |
| Voice Narration | 2-5min | CPU (TTS) |
| Visual Generation | 1-2min | CPU (Stock) |
| Video Assembly | 1-3min | CPU (FFmpeg) |
| **Total** | **5-15min** | **CPU** |

## Next Steps

1. ✅ **Verify Setup** - Run examples
2. ✅ **Generate First Video** - Try `python main.py --topic "Test"`
3. ✅ **Explore API** - Visit http://localhost:8000/docs
4. ✅ **Customize** - Edit templates and configs
5. ✅ **Share** - Deploy or share videos!

## Getting Help

- **Documentation**: See [docs/](../docs/) folder
- **Examples**: See [examples/](../examples/) folder  
- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions

---

**Happy video generation! 🎬**
