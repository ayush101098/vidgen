import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Optional

load_dotenv()

class OllamaConfig(BaseModel):
    base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    model: str = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
    timeout: int = 300

class TTSConfig(BaseModel):
    model: str = os.getenv("TTS_MODEL", "tts_models/en/ljspeech/glow-tts")
    device: str = "cpu"  # Set to "cuda" if GPU available
    sample_rate: int = 22050
    silence_duration_ms: int = 300

class VideoGenerationConfig(BaseModel):
    fps: int = int(os.getenv("VIDEO_FPS", "24"))
    resolution: str = os.getenv("VIDEO_RESOLUTION", "1920x1080")
    bitrate: str = "5000k"
    codec: str = "libx264"

class StableDiffusionConfig(BaseModel):
    enabled: bool = os.getenv("SD_ENABLED", "false").lower() == "true"
    base_url: str = os.getenv("SD_URL", "http://localhost:7860")
    steps: int = 20
    guidance_scale: float = 7.5
    model: str = "runwayml/stable-diffusion-v1-5"

class APIConfig(BaseModel):
    pexels_api_key: Optional[str] = os.getenv("PEXELS_API_KEY")

class PathsConfig(BaseModel):
    output_dir: Path = Path(os.getenv("OUTPUT_DIR", "./output"))
    temp_dir: Path = Path(os.getenv("TEMP_DIR", "./tmp"))
    ffmpeg_path: str = os.getenv("FFMPEG_PATH", "ffmpeg")
    ffprobe_path: str = os.getenv("FFPROBE_PATH", "ffprobe")
    
    def __init__(self, **data):
        super().__init__(**data)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.temp_dir.mkdir(parents=True, exist_ok=True)

class Config(BaseModel):
    ollama: OllamaConfig = OllamaConfig()
    tts: TTSConfig = TTSConfig()
    video: VideoGenerationConfig = VideoGenerationConfig()
    stable_diffusion: StableDiffusionConfig = StableDiffusionConfig()
    api: APIConfig = APIConfig()
    paths: PathsConfig = PathsConfig()

# Global config instance
config = Config()
