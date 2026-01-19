from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

class ScriptTemplate(str, Enum):
    ANALYTICAL = "analytical"
    CASUAL = "casual"
    EDUCATIONAL = "educational"

class GenerateScriptRequest(BaseModel):
    topic: str = Field(..., description="Topic for video script", min_length=5, max_length=200)
    duration: int = Field(default=180, description="Desired script duration in seconds", ge=30, le=600)
    template: ScriptTemplate = Field(default=ScriptTemplate.ANALYTICAL, description="Script template style")
    num_segments: int = Field(default=5, description="Number of script segments", ge=3, le=10)

class ScriptSegmentResponse(BaseModel):
    index: int
    text: str
    duration: float
    type: str
    emphasis_text: Optional[List[str]] = None
    tags: Optional[List[str]] = None

class GenerateScriptResponse(BaseModel):
    success: bool
    topic: str
    title: str
    description: str
    total_duration: float
    segments: List[ScriptSegmentResponse]
    script_text: str

class HealthResponse(BaseModel):
    status: str
    ollama_connected: bool
    tts_ready: bool
    message: str

class ErrorResponse(BaseModel):
    error: str
    detail: str
    code: int
