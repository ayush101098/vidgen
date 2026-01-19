#!/usr/bin/env python3
"""
Example: Generate Script Only

Demonstrates how to use the script generation layer independently.
"""

from src.layers.script_generator import ScriptGenerator
from src.utils.logger import get_logger

logger = get_logger()

def main():
    logger.info("=" * 60)
    logger.info("Example: Script Generation")
    logger.info("=" * 60)
    
    # Initialize generator
    generator = ScriptGenerator()
    
    # Generate script with different templates
    templates = ["analytical", "casual", "educational"]
    
    for template in templates:
        logger.info(f"\n--- Template: {template.upper()} ---\n")
        
        script = generator.generate_script(
            topic="The Impact of Artificial Intelligence",
            template=template,
            num_segments=3
        )
        
        logger.info(f"Title: {script.title}")
        logger.info(f"Duration: {script.total_duration:.0f}s")
        logger.info(f"Segments: {len(script.segments)}\n")
        
        for segment in script.segments:
            logger.info(f"[{segment.scene_type.value.upper()}] ({segment.duration:.0f}s)")
            logger.info(f"  {segment.text[:100]}...")
            if segment.emphasis_text:
                logger.info(f"  Emphasis: {segment.emphasis_text}")
            logger.info()

if __name__ == "__main__":
    main()
