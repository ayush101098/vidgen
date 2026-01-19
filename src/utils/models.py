from pydantic import BaseModel
from typing import List, Dict, Optional
from enum import Enum

class SceneType(str, Enum):
    HOOK = "hook"
    EXPLANATION = "explanation"
    EVIDENCE = "evidence"
    CTA = "cta"

class ScriptSegment(BaseModel):
    text: str
    duration: float  # Duration in seconds
    scene_type: SceneType
    emphasis_text: Optional[List[str]] = None
    clip_tags: Optional[List[str]] = None

class Script(BaseModel):
    topic: str
    segments: List[ScriptSegment]
    total_duration: float
    title: str
    description: str

class AudioSegment(BaseModel):
    segment_index: int
    audio_path: str
    duration: float
    text: str

class VisualClip(BaseModel):
    path: str
    duration: float
    start_time: float
    clip_type: str  # "stock", "generated", "text_overlay"
    tags: List[str]

class VideoScene(BaseModel):
    segment_index: int
    text: str
    audio_path: str
    visual_clips: List[VisualClip]
    emphasis_text: Optional[List[str]] = None
    duration: float

class VideoProject(BaseModel):
    topic: str
    script: Script
    audio_segments: List[AudioSegment]
    scenes: List[VideoScene]
    output_path: str

class GenerationConfig(BaseModel):
    topic: str
    script_template: str = "analytical"  # analytical, casual, educational
    voice_style: str = "neutral"  # neutral, energetic, calm
    visual_style: str = "abstract"  # abstract, realistic, animated
    use_ai_visuals: bool = True
    use_stock_videos: bool = True
    music: Optional[str] = None
