"""Main entry point for video generation"""

import sys
import argparse
import json
from pathlib import Path

from src.pipeline import VideoGenerationPipeline
from src.utils.models import GenerationConfig
from src.utils.logger import get_logger

logger = get_logger()

def main():
    parser = argparse.ArgumentParser(
        description="Open Source Video Generation System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --topic "Why Money Systems Fail"
  python main.py --topic "Understanding AI" --template analytical
  python main.py --config examples/config.json
        """
    )
    
    parser.add_argument(
        "--topic",
        type=str,
        help="Topic for video generation"
    )
    parser.add_argument(
        "--template",
        type=str,
        choices=["analytical", "casual", "educational"],
        default="analytical",
        help="Script template style (default: analytical)"
    )
    parser.add_argument(
        "--voice-style",
        type=str,
        choices=["neutral", "energetic", "calm"],
        default="neutral",
        help="Voice generation style (default: neutral)"
    )
    parser.add_argument(
        "--config",
        type=str,
        help="Path to configuration JSON file"
    )
    parser.add_argument(
        "--output",
        type=str,
        help="Output directory for generated video"
    )
    
    args = parser.parse_args()
    
    try:
        # Load configuration
        if args.config:
            logger.info(f"Loading config from {args.config}")
            with open(args.config, 'r') as f:
                config_data = json.load(f)
            gen_config = GenerationConfig(**config_data)
        elif args.topic:
            gen_config = GenerationConfig(
                topic=args.topic,
                script_template=args.template,
                voice_style=args.voice_style
            )
        else:
            parser.print_help()
            sys.exit(1)
        
        # Generate video
        logger.info("=" * 60)
        logger.info("VIDEO GENERATION PIPELINE STARTED")
        logger.info("=" * 60)
        
        pipeline = VideoGenerationPipeline()
        output_video = pipeline.generate(gen_config)
        
        logger.info("=" * 60)
        logger.info("VIDEO GENERATION COMPLETE")
        logger.info("=" * 60)
        logger.info(f"Output: {output_video}")
        
        # Print summary
        summary = pipeline.get_session_summary()
        logger.info(f"\nSession Summary:")
        logger.info(f"  Directory: {summary['session_dir']}")
        logger.info(f"  Files generated: {len(summary['output_files'])}")
        
        return 0
    
    except KeyboardInterrupt:
        logger.warning("Generation interrupted by user")
        return 130
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}", exc_info=True)
        return 1

if __name__ == "__main__":
    sys.exit(main())
