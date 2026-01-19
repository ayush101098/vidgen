# 🏗️ Complete Implementation Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                  OPEN SOURCE VIDEO GENERATION                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  INPUT: Topic String (e.g., "Why Money Systems Fail")            │
│         ↓                                                          │
│  ┌──────────────────────────────────────────────────────┐        │
│  │ LAYER 1: SCRIPT GENERATION (Ollama LLM)             │        │
│  ├──────────────────────────────────────────────────────┤        │
│  │ • Ollama (llama3.1:8b, mistral, phi-3)             │        │
│  │ • Prompt Engineering Templates                      │        │
│  │ • Output: Structured Script with Segments          │        │
│  │ • Timing: 30-60 seconds                            │        │
│  │ • Cost: $0 (completely free)                       │        │
│  └──────────────────────────────────────────────────────┘        │
│         ↓                                                          │
│  ┌──────────────────────────────────────────────────────┐        │
│  │ LAYER 2: VOICE GENERATION (Coqui TTS)              │        │
│  ├──────────────────────────────────────────────────────┤        │
│  │ • Coqui TTS (Glow-TTS, Tacotron2)                  │        │
│  │ • Paragraph-by-paragraph processing                │        │
│  │ • Silence Padding (300ms between segments)         │        │
│  │ • Output: WAV files + concatenated audio           │        │
│  │ • Timing: 2-5 minutes                              │        │
│  │ • Cost: $0 (local inference)                       │        │
│  └──────────────────────────────────────────────────────┘        │
│         ↓                                                          │
│  ┌──────────────────────────────────────────────────────┐        │
│  │ LAYER 3: VISUALS (Stock + AI)                       │        │
│  ├──────────────────────────────────────────────────────┤        │
│  │ A. Stock Videos:                                   │        │
│  │    • Pexels API (free tier)                        │        │
│  │    • Pixabay (free)                                │        │
│  │    • Mixkit (free)                                 │        │
│  │    • Local cache system                            │        │
│  │                                                     │        │
│  │ B. Generative AI:                                  │        │
│  │    • Stable Diffusion (local or API)              │        │
│  │    • Text overlays (PIL)                           │        │
│  │    • Scene-specific prompts                        │        │
│  │                                                     │        │
│  │ • Output: Mixed video clips + images              │        │
│  │ • Timing: 1-2 minutes                             │        │
│  │ • Cost: $0 (mostly free, optional API)            │        │
│  └──────────────────────────────────────────────────────┘        │
│         ↓                                                          │
│  ┌──────────────────────────────────────────────────────┐        │
│  │ LAYER 4: VIDEO ASSEMBLY (FFmpeg)                   │        │
│  ├──────────────────────────────────────────────────────┤        │
│  │ • Video composition & scaling                      │        │
│  │ • Audio synchronization                            │        │
│  │ • Text overlays with timing                        │        │
│  │ • Effects: fade, zoom, transitions                │        │
│  │ • Output: Final MP4 video (1920x1080, H.264)      │        │
│  │ • Timing: 1-3 minutes                             │        │
│  │ • Cost: $0 (free tool)                            │        │
│  └──────────────────────────────────────────────────────┘        │
│         ↓                                                          │
│  OUTPUT: Professional Video File                                 │
│         (3-5 minutes, ~50-150MB)                                 │
│                                                                   │
│  API LAYER (Optional FastAPI):                                   │
│  • REST endpoints for all layers                                 │
│  • Background job processing                                     │
│  • Session management                                            │
│  • WebSocket support (future)                                    │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

## Detailed Architecture

### 1. Script Generation Layer

**Location:** `src/layers/script_generator.py`

**Components:**
```python
ScriptGenerator (main class)
├── _call_ollama()           # LLM inference
├── generate_script()        # Main pipeline
├── _parse_script_response() # Response parsing
├── _extract_duration()      # Timing extraction
├── _extract_emphasis_text() # Key points
└── _extract_tags()          # Visual hints

ScriptTemplateManager
├── HOOK_TEMPLATES
├── CTA_TEMPLATES
└── expand_template()
```

**Data Flow:**
```
Topic String
   ↓
Ollama API Call (POST /api/generate)
   ↓
LLM Response (raw text)
   ↓
Parse [HOOK] [EXPLANATION] markers
   ↓
Extract timing, tags, emphasis
   ↓
Script Object (segments + timing)
```

**Technologies:**
- **Ollama**: Local LLM inference
- **Models**: llama3.1:8b (8GB) or mistral (4GB)
- **Prompt Strategy**: Few-shot learning, templates
- **Output**: Structured JSON

### 2. Voice Generation Layer

**Location:** `src/layers/voice_generator.py`

**Components:**
```python
VoiceGenerator (main class)
├── _initialize_model()      # TTS model setup
├── generate_audio_segment() # Single segment
├── generate_audio_segments()# Batch processing
├── add_silence()           # Pacing control
├── concatenate_audio_segments() # Audio merging
└── _get_audio_duration()   # Duration calculation
```

**Data Flow:**
```
Script Segments (text + duration)
   ↓
TTS Model Inference (per segment)
   ↓
WAV Files (segment_000.wav, segment_001.wav...)
   ↓
Add Silence Padding (300ms between)
   ↓
Concatenate All Audio
   ↓
Full Narration (full_narration.wav)
```

**Technologies:**
- **Coqui TTS**: Free text-to-speech
- **Models**: Glow-TTS (fast) or Tacotron2 (quality)
- **Audio Format**: WAV, 22050Hz sample rate
- **Processing**: Segment-by-segment for reliability

### 3. Visuals Generation Layer

**Location:** `src/layers/visual_generator.py`

**Components:**
```python
StockVideoFetcher
├── search_and_download()  # API calls
├── _fetch_pexels()       # Pexels API
├── _fetch_mixkit()       # Mixkit source
└── get_local_clip()      # Cache retrieval

GenerativeVisualGenerator
├── generate_image()       # Text to image
├── generate_images_batch() # Batch mode
└── create_text_overlay_image() # Text graphics

VisualAssembler
├── generate_visuals_for_segment() # Main orchestration
├── _create_prompt()      # AI prompt engineering
└── _create_fallback_clip() # Error handling
```

**Data Flow:**
```
Script Segments + Tags
   ↓
For each segment:
├─ Search stock videos by tags
├─ Download to cache
├─ Generate AI images (if enabled)
├─ Create text overlay
└─ Collect all clips
   ↓
Visual Clips (mixed sources)
```

**Technologies:**
- **Stock Video APIs**: Pexels, Pixabay, Mixkit
- **AI Generation**: Stable Diffusion (optional)
- **Text Graphics**: PIL/Pillow
- **Caching**: Local file storage

### 4. Video Assembly Layer

**Location:** `src/layers/video_assembler.py`

**Components:**
```python
FFmpegAssembler
├── _validate_ffmpeg()     # Dependency check
├── assemble_video()       # Main orchestration
├── _create_base_video_from_clips() # Composition
├── _scale_and_pad_clip()  # Resizing
├── _compose_video()       # Audio mixing
├── add_fade_transition()  # Effects
├── add_zoom_effect()      # Effects
├── create_image_video()   # Still image to video
├── concat_videos()        # Merging
└── add_background_music() # Audio mixing
```

**FFmpeg Filters:**
```
Video Processing:
  scale={width}:{height}:force_original_aspect_ratio=decrease
  pad={width}:{height}:(ow-iw)/2:(oh-ih)/2

Text Overlays:
  drawtext=text='...':fontsize=60:fontcolor=white

Effects:
  fade=t=in:st=0:d=0.5
  fade=t=out:st=X:d=0.5
```

**Data Flow:**
```
Audio + Image/Video Clips
   ↓
Create image→video conversions
   ↓
Scale & pad to target resolution
   ↓
Concatenate all clips
   ↓
Mix audio with video
   ↓
Apply text overlays
   ↓
Add transitions
   ↓
Final MP4 (H.264, AAC)
```

**Technologies:**
- **FFmpeg**: Professional video processing
- **Codec**: H.264 video, AAC audio
- **Resolution**: 1920x1080 (configurable)
- **Format**: MP4 container

### 5. Orchestration Layer

**Location:** `src/pipeline.py`

**Main Pipeline:**
```
VideoGenerationPipeline
├── generate()         # Main entry
├── _generate_script()
├── _generate_audio()
├── _generate_visuals()
├── _assemble_video()
└── get_session_summary()
```

**Session Management:**
```
Session Directory Structure:
  output/
  └── 20240115_120000/          # Timestamp
      ├── script.json           # Generated script
      ├── audio/
      │   ├── segment_000.wav
      │   ├── segment_001.wav
      │   └── manifest.json
      ├── visuals/
      │   ├── generated_000.png
      │   ├── stock_001.mp4
      │   └── manifest.json
      ├── full_narration.wav
      ├── base_video.mp4
      ├── final_video.mp4
      ├── final_with_effects.mp4 # OUTPUT
      └── project.json          # Metadata
```

### 6. REST API Layer

**Location:** `src/api/server.py` (FastAPI)

**Endpoints:**

```python
GET /health
  ├─ Check Ollama connection
  ├─ Check TTS readiness
  └─ Return system status

POST /generate-script
  ├─ Validate request
  ├─ Call ScriptGenerator
  └─ Return structured script

POST /generate-video
  ├─ Create session
  ├─ Queue background task
  └─ Return session_id

GET /status/{session_id}
  ├─ Lookup session
  └─ Return current status

GET /docs
  └─ Swagger UI documentation
```

**Request/Response Models:**
```python
GenerateScriptRequest
├─ topic: str
├─ duration: int
├─ template: ScriptTemplate
└─ num_segments: int

GenerateScriptResponse
├─ success: bool
├─ topic: str
├─ segments: List[ScriptSegmentResponse]
└─ script_text: str
```

## Data Models

### Core Models

```python
ScriptSegment
├─ text: str
├─ duration: float
├─ scene_type: SceneType
├─ emphasis_text: List[str]
└─ clip_tags: List[str]

AudioSegment
├─ segment_index: int
├─ audio_path: str
├─ duration: float
└─ text: str

VisualClip
├─ path: str
├─ duration: float
├─ start_time: float
├─ clip_type: str (stock, generated, text_overlay)
└─ tags: List[str]

VideoScene
├─ segment_index: int
├─ text: str
├─ audio_path: str
├─ visual_clips: List[VisualClip]
├─ emphasis_text: List[str]
└─ duration: float
```

## Configuration Management

**Hierarchy:**
```
1. Environment Variables (.env)
2. Pydantic Config Models (config.py)
3. Runtime Overrides
4. Defaults
```

**Config Structure:**
```python
Config
├─ OllamaConfig
│  ├─ base_url
│  ├─ model
│  └─ timeout
├─ TTSConfig
│  ├─ model
│  ├─ device (cpu/cuda)
│  └─ silence_duration_ms
├─ VideoGenerationConfig
│  ├─ fps
│  ├─ resolution
│  └─ bitrate
├─ StableDiffusionConfig
│  ├─ enabled
│  ├─ base_url
│  └─ parameters
├─ APIConfig
│  └─ pexels_api_key
└─ PathsConfig
   ├─ output_dir
   ├─ temp_dir
   ├─ ffmpeg_path
   └─ ffprobe_path
```

## Performance Considerations

### Optimization Strategies

**1. Model Selection:**
```
phi-3 (3.8B)    → Fastest, good quality
mistral (7B)    → Medium speed, best quality/speed balance
llama3.1 (8B)   → Slowest, best quality
```

**2. Resolution Trade-offs:**
```
1280x720  → Faster, less disk (30-80MB)
1920x1080 → Standard, medium (50-150MB)
2560x1440 → Slow, large (150-300MB)
```

**3. Parallel Processing (Future):**
```
Potential parallelization:
├─ Script generation (sequential, single model)
├─ Audio generation (parallel, independent segments)
├─ Visual generation (parallel, independent clips)
└─ FFmpeg assembly (sequential, I/O intensive)
```

## Error Handling

**Strategy:**
```
1. Validation Errors → 400 Bad Request
2. Missing Resources → 404 Not Found
3. Service Unavailable → 503 Service Unavailable
4. Processing Errors → 500 Internal Server Error
5. Timeout → Custom timeout exception
```

**Fallbacks:**
```
Missing Stock Videos → Generate AI images
Missing AI Images → Create text overlay
Missing Audio → Use silence
Missing Visuals → Create placeholder
```

## Security Considerations

**Current Scope:**
- No authentication (single-user, local)
- No rate limiting
- File access unrestricted

**Production Recommendations:**
```
1. Add API key authentication
2. Implement rate limiting
3. Validate input (injection prevention)
4. Sandbox FFmpeg execution
5. Restrict file access
6. Add request signing
7. Use HTTPS
```

## Deployment Options

### Option 1: Local Development
```bash
# Direct Python execution
python main.py --topic "..."
python -m src.api.server
```

### Option 2: Docker Container
```bash
docker build -t vidgen:latest .
docker run -p 8000:8000 vidgen:latest
```

### Option 3: Docker Compose
```bash
docker-compose up
# Includes Ollama + API + Storage
```

### Option 4: Cloud Deployment (Future)
```
AWS Lambda (Ollama inference not viable)
AWS EC2 (fully supported)
GCP Compute Engine (fully supported)
Azure VMs (fully supported)
```

## Monitoring & Logging

**Log Levels:**
```
DEBUG   → Detailed execution info
INFO    → Pipeline milestones
WARNING → Recoverable issues
ERROR   → Failures requiring attention
```

**Metrics (Future):**
```
├─ Generation time per component
├─ Video quality scores
├─ API response times
├─ Error rates
├─ Resource usage (CPU, memory)
└─ Cache hit rates
```

## Testing Strategy (Future)

```python
Unit Tests:
├─ Script generation parsing
├─ Audio concatenation
├─ Visual clip loading
└─ FFmpeg command building

Integration Tests:
├─ Full pipeline (mock LLM)
├─ API endpoints (mock TTS)
└─ Error scenarios

Performance Tests:
├─ Generation time benchmarks
├─ Memory usage
└─ Disk I/O
```

## Future Roadmap

```
Phase 1 (Current):
✅ Core 4 layers
✅ REST API
✅ CLI interface
✅ Local deployment

Phase 2:
⏳ Batch processing
⏳ Multi-language scripts
⏳ Advanced audio mixing
⏳ Custom branding

Phase 3:
⏳ Web UI dashboard
⏳ Real-time preview
⏳ Advanced effects library
⏳ Community templates

Phase 4:
⏳ Mobile apps
⏳ Cloud integration
⏳ AI model fine-tuning
⏳ Video monetization
```

---

**Architecture Version**: 1.0  
**Last Updated**: January 2026
