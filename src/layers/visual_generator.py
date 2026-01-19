import os
import requests
import json
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from PIL import Image
import io
from src.utils.config import config
from src.utils.logger import get_logger
from src.utils.models import VisualClip

logger = get_logger()

class StockVideoFetcher:
    """Fetches free stock videos from Pexels, Pixabay, Mixkit"""
    
    # Free stock video sources
    STOCK_SOURCES = {
        "pexels": "https://api.pexels.com/videos/search",
        "pixabay": "https://pixabay.com/api/videos/",
        "mixkit": "https://storage.googleapis.com/mixkit-api/static/videos/"
    }
    
    def __init__(self):
        self.pexels_key = config.api.pexels_api_key
        self.cache_dir = config.paths.temp_dir / "stock_videos"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def search_and_download(
        self,
        query: str,
        num_videos: int = 3,
        min_duration: int = 3
    ) -> List[str]:
        """
        Search for stock videos and download them
        
        Args:
            query: Search query
            num_videos: Number of videos to download
            min_duration: Minimum video duration in seconds
            
        Returns:
            List of local file paths to downloaded videos
        """
        logger.info(f"Searching for stock videos: {query}")
        
        videos = []
        
        # Try Pexels first (free with API key)
        if self.pexels_key:
            videos.extend(self._fetch_pexels(query, num_videos))
        
        # Fallback to Mixkit (no key needed)
        if len(videos) < num_videos:
            videos.extend(self._fetch_mixkit(query, num_videos - len(videos)))
        
        logger.info(f"Found {len(videos)} videos")
        return videos[:num_videos]
    
    def _fetch_pexels(self, query: str, num_videos: int) -> List[str]:
        """Fetch videos from Pexels API"""
        try:
            headers = {"Authorization": self.pexels_key}
            params = {
                "query": query,
                "per_page": num_videos,
                "page": 1
            }
            
            response = requests.get(
                self.STOCK_SOURCES["pexels"],
                headers=headers,
                params=params,
                timeout=10
            )
            response.raise_for_status()
            
            data = response.json()
            videos = []
            
            for video in data.get("videos", []):
                video_file = video["video_files"][0]  # Get smallest resolution
                video_url = video_file["link"]
                filename = f"pexels_{video['id']}.mp4"
                filepath = self.cache_dir / filename
                
                if filepath.exists():
                    logger.info(f"Video already cached: {filename}")
                    videos.append(str(filepath))
                else:
                    logger.info(f"Downloading Pexels video: {filename}")
                    self._download_file(video_url, filepath)
                    videos.append(str(filepath))
            
            return videos
        
        except Exception as e:
            logger.warning(f"Error fetching from Pexels: {str(e)}")
            return []
    
    def _fetch_mixkit(self, query: str, num_videos: int) -> List[str]:
        """Fetch videos from Mixkit (no API key needed)"""
        try:
            # Mixkit requires manual URL construction
            # For demo purposes, we'll create placeholder videos
            logger.warning("Mixkit fetching requires additional setup. Creating demo videos.")
            return []
        
        except Exception as e:
            logger.warning(f"Error fetching from Mixkit: {str(e)}")
            return []
    
    def _download_file(self, url: str, filepath: Path):
        """Download file from URL"""
        try:
            response = requests.get(url, stream=True, timeout=30)
            response.raise_for_status()
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            logger.info(f"Downloaded: {filepath}")
        except Exception as e:
            logger.error(f"Error downloading {url}: {str(e)}")
            raise
    
    def get_local_clip(self, tag: str, duration: float = 5.0) -> Optional[str]:
        """Get a cached clip by tag (for demo/local use)"""
        cache_file = self.cache_dir / f"{tag}.mp4"
        if cache_file.exists():
            return str(cache_file)
        return None


class GenerativeVisualGenerator:
    """Generates visuals using Stable Diffusion (local Automatic1111)"""
    
    def __init__(self):
        self.enabled = config.stable_diffusion.enabled
        self.base_url = config.stable_diffusion.base_url
        self.output_dir = config.paths.temp_dir / "generated_images"
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_image(
        self,
        prompt: str,
        output_filename: str = None
    ) -> Optional[str]:
        """
        Generate image using Stable Diffusion
        
        Args:
            prompt: Text prompt for image generation
            output_filename: Name of output file
            
        Returns:
            Path to generated image or None if SD not available
        """
        if not self.enabled:
            logger.warning("Stable Diffusion not enabled in config")
            return None
        
        try:
            logger.info(f"Generating image with prompt: {prompt[:50]}...")
            
            payload = {
                "prompt": prompt,
                "negative_prompt": "blurry, low quality, distorted",
                "steps": config.stable_diffusion.steps,
                "guidance_scale": config.stable_diffusion.guidance_scale,
                "seed": -1,
            }
            
            response = requests.post(
                f"{self.base_url}/sdapi/v1/txt2img",
                json=payload,
                timeout=60
            )
            response.raise_for_status()
            
            data = response.json()
            
            if not output_filename:
                import time
                output_filename = f"generated_{int(time.time())}.png"
            
            output_path = self.output_dir / output_filename
            
            # Decode base64 image
            import base64
            image_data = base64.b64decode(data["images"][0])
            
            with open(output_path, 'wb') as f:
                f.write(image_data)
            
            logger.info(f"Generated image: {output_path}")
            return str(output_path)
        
        except requests.exceptions.ConnectionError:
            logger.warning(f"Cannot connect to Stable Diffusion at {self.base_url}")
            return None
        except Exception as e:
            logger.error(f"Error generating image: {str(e)}")
            return None
    
    def generate_images_batch(
        self,
        prompts: List[str],
        base_filename: str = "generated"
    ) -> List[str]:
        """Generate multiple images"""
        images = []
        
        for idx, prompt in enumerate(prompts):
            filename = f"{base_filename}_{idx:03d}.png"
            image_path = self.generate_image(prompt, filename)
            if image_path:
                images.append(image_path)
        
        return images
    
    @staticmethod
    def create_text_overlay_image(
        text: str,
        width: int = 1920,
        height: int = 1080,
        output_path: str = None
    ) -> str:
        """Create a simple text overlay image"""
        from PIL import Image, ImageDraw, ImageFont
        
        logger.info(f"Creating text overlay image: {text[:30]}...")
        
        # Create image with dark background
        img = Image.new('RGB', (width, height), color=(20, 20, 30))
        draw = ImageDraw.Draw(img)
        
        # Try to use a better font if available
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 80)
        except:
            font = ImageFont.load_default()
        
        # Center text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        # Draw text with outline
        outline_width = 3
        for adj_x in range(-outline_width, outline_width + 1):
            for adj_y in range(-outline_width, outline_width + 1):
                draw.text(
                    (x + adj_x, y + adj_y),
                    text,
                    font=font,
                    fill=(0, 0, 0)
                )
        
        # Draw main text
        draw.text((x, y), text, font=font, fill=(255, 255, 255))
        
        if not output_path:
            output_path = f"text_overlay_{int(time.time())}.png"
        
        img.save(output_path)
        logger.info(f"Saved text overlay: {output_path}")
        
        return output_path


class VisualAssembler:
    """Orchestrates visual generation and selection"""
    
    def __init__(self):
        self.stock_fetcher = StockVideoFetcher()
        self.gen_visual = GenerativeVisualGenerator()
    
    def generate_visuals_for_segment(
        self,
        segment_text: str,
        scene_type: str,
        clip_tags: List[str],
        duration: float
    ) -> List[VisualClip]:
        """Generate or fetch visuals for a script segment"""
        
        clips = []
        
        logger.info(f"Generating visuals for: {segment_text[:40]}...")
        
        # Strategy: Use stock videos for most things, AI for creative shots
        if scene_type in ["hook", "cta"]:
            # Use AI-generated visuals for emphasis
            prompt = self._create_prompt(segment_text, scene_type)
            image_path = self.gen_visual.generate_image(prompt)
            
            if image_path:
                clips.append(VisualClip(
                    path=image_path,
                    duration=min(duration, 3.0),
                    start_time=0,
                    clip_type="generated",
                    tags=clip_tags
                ))
        
        # Add stock video for body
        if clip_tags:
            stock_paths = self.stock_fetcher.search_and_download(
                ' '.join(clip_tags[:2]),
                num_videos=1
            )
            
            if stock_paths:
                clips.append(VisualClip(
                    path=stock_paths[0],
                    duration=duration,
                    start_time=0,
                    clip_type="stock",
                    tags=clip_tags
                ))
        
        # Add text overlay for emphasis
        text_overlay_path = GenerativeVisualGenerator.create_text_overlay_image(
            segment_text[:30] + "...",
            output_path=str(config.paths.temp_dir / f"text_{id(segment_text)}.png")
        )
        
        if text_overlay_path:
            clips.append(VisualClip(
                path=text_overlay_path,
                duration=duration * 0.7,
                start_time=duration * 0.15,
                clip_type="text_overlay",
                tags=["text"]
            ))
        
        return clips if clips else self._create_fallback_clip(duration)
    
    def _create_prompt(self, text: str, scene_type: str) -> str:
        """Create AI image prompt from segment text"""
        prompts = {
            "hook": f"abstract, cinematic, attention-grabbing visualization of: {text[:40]}",
            "explanation": f"minimalist diagram representing: {text[:40]}",
            "evidence": f"data visualization, charts, proof concept: {text[:40]}",
            "cta": f"inspiring, actionable visual for: {text[:40]}"
        }
        
        return prompts.get(scene_type, f"abstract visualization of: {text[:40]}")
    
    def _create_fallback_clip(self, duration: float) -> List[VisualClip]:
        """Create fallback clip when no visuals available"""
        logger.warning("Creating fallback visual clip")
        
        text_path = GenerativeVisualGenerator.create_text_overlay_image(
            "Video Content",
            output_path=str(config.paths.temp_dir / "fallback.png")
        )
        
        return [VisualClip(
            path=text_path,
            duration=duration,
            start_time=0,
            clip_type="text_overlay",
            tags=["fallback"]
        )]

