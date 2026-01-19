#!/usr/bin/env python3
"""
Generate Video: Why Most Money Systems Fail

This script generates a complete video from the provided script using the video pipeline.
"""

import sys
sys.path.insert(0, '/tmp/vidgen')

from src.pipeline import VideoGenerationPipeline
from src.utils.models import GenerationConfig
from src.utils.logger import get_logger
import json

logger = get_logger()

def main():
    logger.info("=" * 70)
    logger.info("VIDEO GENERATION: Why Most Money Systems Fail")
    logger.info("=" * 70)
    
    # Configuration for video generation
    config = GenerationConfig(
        topic="Why Most Money Systems Fail (Even When They Work at First)",
        script_template="analytical",
        duration=600,  # 10 minutes
        num_segments=8,  # Main sections of the script
        voice_style="calm",
        visual_style="abstract",
        use_ai_visuals=True,
        use_stock_videos=True
    )
    
    logger.info("\n📋 Configuration:")
    logger.info(f"  Topic: {config.topic}")
    logger.info(f"  Template: {config.script_template}")
    logger.info(f"  Duration: {config.duration}s ({config.duration/60:.1f} min)")
    logger.info(f"  Segments: {config.num_segments}")
    logger.info(f"  Voice Style: {config.voice_style}")
    logger.info(f"  Visual Style: {config.visual_style}")
    
    try:
        # Initialize pipeline
        logger.info("\n🎬 Initializing Video Generation Pipeline...")
        pipeline = VideoGenerationPipeline()
        
        # Generate video
        logger.info("\n▶️  Starting video generation...")
        logger.info("   This may take several minutes depending on your system...")
        
        output_path = pipeline.generate(config)
        
        logger.info("\n" + "=" * 70)
        logger.info("✅ VIDEO GENERATION COMPLETE")
        logger.info("=" * 70)
        logger.info(f"\n📁 Output Video: {output_path}")
        logger.info(f"\n📊 Details:")
        logger.info(f"   • Duration: ~{config.duration/60:.1f} minutes")
        logger.info(f"   • Template: {config.script_template}")
        logger.info(f"   • Voice: {config.voice_style}")
        logger.info(f"\n📝 Next steps:")
        logger.info(f"   1. Review the generated video")
        logger.info(f"   2. Edit if needed (chapters, timing, etc.)")
        logger.info(f"   3. Upload to your platform")
        
        return output_path
        
    except Exception as e:
        logger.error(f"\n❌ ERROR during video generation: {str(e)}", exc_info=True)
        return None

if __name__ == "__main__":
    output_video = main()
    sys.exit(0 if output_video else 1)
