"""
FastAPI REST API Server for Video Generation Pipeline

Endpoints:
  GET  /health              - Health check
  POST /generate-script     - Generate video script
  POST /generate-voice      - Generate voice narration
  POST /generate-video      - Full video generation
  GET  /status/{session_id} - Get generation status
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
import uuid
from typing import Dict, Optional

from src.api.models import (
    GenerateScriptRequest, GenerateScriptResponse, ScriptSegmentResponse,
    HealthResponse, ErrorResponse
)
from src.layers.script_generator import ScriptGenerator
from src.utils.config import config
from src.utils.logger import get_logger
from src.utils.models import GenerationConfig
from src.pipeline import VideoGenerationPipeline

logger = get_logger()

# Session storage
sessions: Dict[str, dict] = {}

# Initialize components
script_generator = None
pipeline = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    global script_generator, pipeline
    
    # Startup
    logger.info("Starting Video Generation API Server")
    try:
        script_generator = ScriptGenerator()
        pipeline = VideoGenerationPipeline()
        logger.info("✓ API Server initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize API: {str(e)}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down API Server")
    logger.info("✓ API Server shutdown complete")

# Create FastAPI app
app = FastAPI(
    title="Video Generation API",
    description="Open Source Video Generation System REST API",
    version="0.1.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint
    
    Returns:
        HealthResponse with status information
    """
    try:
        # Check Ollama connection
        ollama_connected = False
        try:
            import requests
            response = requests.get(f"{config.ollama.base_url}/api/tags", timeout=2)
            ollama_connected = response.status_code == 200
        except:
            pass
        
        return HealthResponse(
            status="healthy" if ollama_connected else "degraded",
            ollama_connected=ollama_connected,
            tts_ready=script_generator is not None,
            message="API is operational" if ollama_connected else "Ollama not connected"
        )
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-script", response_model=GenerateScriptResponse)
async def generate_script(request: GenerateScriptRequest):
    """
    Generate video script
    
    Args:
        request: GenerateScriptRequest with topic, duration, template, etc.
        
    Returns:
        GenerateScriptResponse with generated script and segments
        
    Example:
        {
            "topic": "Why Money Systems Fail",
            "duration": 180,
            "template": "analytical",
            "num_segments": 5
        }
    """
    try:
        logger.info(f"Received script generation request: {request.topic}")
        
        if not script_generator:
            raise HTTPException(
                status_code=503,
                detail="Script generator not initialized"
            )
        
        # Generate script
        script = script_generator.generate_script(
            topic=request.topic,
            template=request.template.value,
            num_segments=request.num_segments
        )
        
        # Build response segments
        segments = [
            ScriptSegmentResponse(
                index=idx,
                text=segment.text,
                duration=segment.duration,
                type=segment.scene_type.value,
                emphasis_text=segment.emphasis_text,
                tags=segment.clip_tags
            )
            for idx, segment in enumerate(script.segments)
        ]
        
        # Combine script text
        script_text = "\n\n".join([
            f"[{segment.scene_type.value.upper()}] {segment.text}"
            for segment in script.segments
        ])
        
        response = GenerateScriptResponse(
            success=True,
            topic=script.topic,
            title=script.title,
            description=script.description,
            total_duration=script.total_duration,
            segments=segments,
            script_text=script_text
        )
        
        logger.info(f"✓ Script generated successfully: {len(segments)} segments")
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating script: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error generating script: {str(e)}"
        )

@app.post("/generate-video")
async def generate_video(
    request: GenerateScriptRequest,
    background_tasks: BackgroundTasks
):
    """
    Generate complete video in background
    
    Args:
        request: GenerateScriptRequest
        background_tasks: FastAPI background tasks
        
    Returns:
        Session ID for tracking progress
    """
    try:
        session_id = str(uuid.uuid4())
        
        logger.info(f"Started video generation session: {session_id}")
        
        # Store session
        sessions[session_id] = {
            "status": "processing",
            "topic": request.topic,
            "progress": 0,
            "output": None,
            "error": None
        }
        
        # Add background task
        background_tasks.add_task(
            _generate_video_background,
            session_id,
            request
        )
        
        return {
            "session_id": session_id,
            "status": "processing",
            "message": "Video generation started"
        }
    
    except Exception as e:
        logger.error(f"Error starting video generation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

async def _generate_video_background(session_id: str, request: GenerateScriptRequest):
    """Background task for video generation"""
    try:
        sessions[session_id]["progress"] = 10
        
        # Create generation config
        gen_config = GenerationConfig(
            topic=request.topic,
            script_template=request.template.value,
            voice_style="neutral",
            visual_style="abstract",
            use_ai_visuals=True,
            use_stock_videos=True
        )
        
        sessions[session_id]["progress"] = 20
        
        # Generate video
        output_path = pipeline.generate(gen_config)
        
        sessions[session_id]["status"] = "completed"
        sessions[session_id]["progress"] = 100
        sessions[session_id]["output"] = output_path
        
        logger.info(f"✓ Video generation completed: {session_id}")
    
    except Exception as e:
        logger.error(f"Background generation error: {str(e)}")
        sessions[session_id]["status"] = "failed"
        sessions[session_id]["error"] = str(e)

@app.get("/status/{session_id}")
async def get_status(session_id: str):
    """
    Get generation status
    
    Args:
        session_id: Session ID from /generate-video
        
    Returns:
        Status information
    """
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return sessions[session_id]

@app.get("/")
async def root():
    """Root endpoint with API documentation"""
    return {
        "service": "Video Generation API",
        "version": "0.1.0",
        "endpoints": {
            "GET /health": "Health check",
            "POST /generate-script": "Generate video script",
            "POST /generate-video": "Generate complete video",
            "GET /status/{session_id}": "Get generation status",
            "GET /docs": "Interactive API documentation (Swagger UI)",
            "GET /redoc": "Alternative API documentation (ReDoc)"
        },
        "docs_url": "/docs",
        "openapi_url": "/openapi.json"
    }

# Error handlers

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return {
        "error": "Internal server error",
        "detail": str(exc)
    }

if __name__ == "__main__":
    import uvicorn
    
    logger.info("Starting Video Generation API Server")
    logger.info(f"Listening on http://0.0.0.0:8000")
    logger.info(f"Swagger UI: http://localhost:8000/docs")
    
    uvicorn.run(
        "src.api.server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
