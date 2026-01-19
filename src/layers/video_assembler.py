import subprocess
import os
import json
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from src.utils.config import config
from src.utils.logger import get_logger
from src.utils.models import VisualClip

logger = get_logger()

class FFmpegAssembler:
    """Handles video assembly using FFmpeg"""
    
    def __init__(self):
        self.ffmpeg_path = config.paths.ffmpeg_path
        self.ffprobe_path = config.paths.ffprobe_path
        self.fps = config.video.fps
        self.resolution = config.video.resolution
        self.bitrate = config.video.bitrate
        self.codec = config.video.codec
        
        # Validate FFmpeg availability
        self._validate_ffmpeg()
    
    def _validate_ffmpeg(self):
        """Check if FFmpeg and FFprobe are available"""
        try:
            subprocess.run(
                [self.ffmpeg_path, "-version"],
                capture_output=True,
                check=True
            )
            logger.info("FFmpeg found")
        except (FileNotFoundError, subprocess.CalledProcessError):
            logger.error(f"FFmpeg not found at {self.ffmpeg_path}. Please install FFmpeg.")
            raise
    
    def assemble_video(
        self,
        audio_path: str,
        clips: List[Dict],
        text_overlays: List[Dict],
        output_path: str
    ) -> str:
        """
        Assemble video from audio, visual clips, and text overlays
        
        Args:
            audio_path: Path to audio narration file
            clips: List of video clips with timing info
            text_overlays: List of text overlays with timing info
            output_path: Output video path
            
        Returns:
            Path to assembled video
        """
        logger.info(f"Starting video assembly")
        
        try:
            # Get audio duration
            audio_duration = self._get_duration(audio_path)
            logger.info(f"Audio duration: {audio_duration:.2f}s")
            
            # Create FFmpeg filter complex for compositing
            # This is a simplified version - full implementation would be more complex
            
            # Build base video from clips
            base_video = self._create_base_video_from_clips(clips, audio_duration)
            
            # Compose video with audio and text overlays
            output_path = self._compose_video(
                base_video,
                audio_path,
                text_overlays,
                output_path,
                audio_duration
            )
            
            logger.info(f"Video assembled successfully: {output_path}")
            return output_path
        
        except Exception as e:
            logger.error(f"Error assembling video: {str(e)}")
            raise
    
    def _create_base_video_from_clips(
        self,
        clips: List[Dict],
        duration: float
    ) -> str:
        """Create base video from clips"""
        
        logger.info(f"Creating base video from {len(clips)} clips")
        
        # Create concat file
        concat_file = config.paths.temp_dir / "concat_list.txt"
        
        with open(concat_file, 'w') as f:
            for clip in clips:
                clip_path = clip['path']
                clip_duration = clip.get('duration', duration)
                
                # Scale and pad to resolution
                scaled_clip = self._scale_and_pad_clip(clip_path, clip_duration)
                f.write(f"file '{scaled_clip}'\n")
        
        output_video = config.paths.temp_dir / "base_video.mp4"
        
        # Concatenate clips
        cmd = [
            self.ffmpeg_path,
            "-f", "concat",
            "-safe", "0",
            "-i", str(concat_file),
            "-c", "copy",
            "-y",
            str(output_video)
        ]
        
        self._run_ffmpeg(cmd)
        return str(output_video)
    
    def _scale_and_pad_clip(self, clip_path: str, duration: float) -> str:
        """Scale and pad clip to target resolution"""
        
        output_path = config.paths.temp_dir / f"scaled_{Path(clip_path).stem}.mp4"
        
        width, height = self.resolution.split('x')
        
        # FFmpeg scale filter to fit resolution
        # Use 'scale' to resize and 'pad' to center
        filter_str = f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2"
        
        cmd = [
            self.ffmpeg_path,
            "-i", clip_path,
            "-vf", filter_str,
            "-c:v", self.codec,
            "-b:v", self.bitrate,
            "-y",
            str(output_path)
        ]
        
        self._run_ffmpeg(cmd, show_output=False)
        return str(output_path)
    
    def _compose_video(
        self,
        base_video: str,
        audio_path: str,
        text_overlays: List[Dict],
        output_path: str,
        duration: float
    ) -> str:
        """Compose final video with audio and text overlays"""
        
        logger.info("Composing final video with audio and overlays")
        
        # Build filter complex for text overlays
        filter_parts = []
        overlay_index = 0
        
        for overlay in text_overlays:
            start_time = overlay.get('start_time', 0)
            end_time = overlay.get('end_time', duration)
            text = overlay.get('text', '')
            
            # Create text filter
            text_filter = (
                f"drawtext=text='{text}':fontsize=60:fontcolor=white:"
                f"x=(w-text_w)/2:y=(h-text_h)/2:"
                f"enable='between(t,{start_time},{end_time})'"
            )
            filter_parts.append(text_filter)
        
        # Combine all filters
        if filter_parts:
            filter_complex = ','.join(filter_parts)
        else:
            filter_complex = "copy"
        
        # Build FFmpeg command
        cmd = [
            self.ffmpeg_path,
            "-i", base_video,
            "-i", audio_path,
            "-vf", filter_complex,
            "-c:v", self.codec,
            "-b:v", self.bitrate,
            "-c:a", "aac",
            "-b:a", "128k",
            "-shortest",
            "-y",
            output_path
        ]
        
        self._run_ffmpeg(cmd)
        return output_path
    
    def add_fade_transition(
        self,
        input_path: str,
        output_path: str,
        fade_duration: float = 0.5
    ) -> str:
        """Add fade in/out transitions"""
        
        logger.info(f"Adding fade transitions to {input_path}")
        
        total_duration = self._get_duration(input_path)
        
        # Fade in at start, fade out at end
        filter_str = f"fade=t=in:st=0:d={fade_duration},fade=t=out:st={total_duration - fade_duration}:d={fade_duration}"
        
        cmd = [
            self.ffmpeg_path,
            "-i", input_path,
            "-vf", filter_str,
            "-c:v", self.codec,
            "-b:v", self.bitrate,
            "-c:a", "aac",
            "-b:a", "128k",
            "-y",
            output_path
        ]
        
        self._run_ffmpeg(cmd)
        return output_path
    
    def add_zoom_effect(
        self,
        input_path: str,
        output_path: str,
        zoom_speed: float = 0.05
    ) -> str:
        """Add slow zoom effect to video"""
        
        logger.info(f"Adding zoom effect to {input_path}")
        
        total_duration = self._get_duration(input_path)
        zoom_amount = f"min(zoom,1+{zoom_speed}*t)"
        
        # Scale filter with time-based zoom
        filter_str = f"scale=iw*{zoom_amount}:ih*{zoom_amount},crop=iw:ih"
        
        cmd = [
            self.ffmpeg_path,
            "-i", input_path,
            "-vf", filter_str,
            "-c:v", self.codec,
            "-b:v", self.bitrate,
            "-c:a", "aac",
            "-b:a", "128k",
            "-y",
            output_path
        ]
        
        self._run_ffmpeg(cmd)
        return output_path
    
    def _get_duration(self, file_path: str) -> float:
        """Get duration of media file in seconds"""
        
        try:
            cmd = [
                self.ffprobe_path,
                "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1:nokey=1",
                file_path
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            duration = float(result.stdout.strip())
            
            return duration
        
        except Exception as e:
            logger.error(f"Error getting duration of {file_path}: {str(e)}")
            raise
    
    def _run_ffmpeg(self, cmd: List[str], show_output: bool = True):
        """Run FFmpeg command"""
        
        logger.debug(f"Running FFmpeg: {' '.join(cmd)}")
        
        try:
            if show_output:
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True
                )
                for line in process.stdout:
                    if line.strip():
                        logger.debug(f"FFmpeg: {line.strip()}")
                process.wait()
            else:
                subprocess.run(cmd, capture_output=True, check=True)
            
        except subprocess.CalledProcessError as e:
            logger.error(f"FFmpeg command failed: {e}")
            raise
    
    def create_image_video(
        self,
        image_path: str,
        duration: float,
        output_path: str
    ) -> str:
        """Create video from single image with specified duration"""
        
        logger.info(f"Creating video from image: {image_path} (duration: {duration}s)")
        
        cmd = [
            self.ffmpeg_path,
            "-loop", "1",
            "-i", image_path,
            "-c:v", self.codec,
            "-t", str(duration),
            "-pix_fmt", "yuv420p",
            "-b:v", self.bitrate,
            "-y",
            output_path
        ]
        
        self._run_ffmpeg(cmd)
        return output_path
    
    def concat_videos(
        self,
        video_paths: List[str],
        output_path: str
    ) -> str:
        """Concatenate multiple videos"""
        
        logger.info(f"Concatenating {len(video_paths)} videos")
        
        # Create concat file
        concat_file = config.paths.temp_dir / "videos_concat.txt"
        with open(concat_file, 'w') as f:
            for video_path in video_paths:
                f.write(f"file '{video_path}'\n")
        
        cmd = [
            self.ffmpeg_path,
            "-f", "concat",
            "-safe", "0",
            "-i", str(concat_file),
            "-c", "copy",
            "-y",
            output_path
        ]
        
        self._run_ffmpeg(cmd)
        return output_path
    
    def add_background_music(
        self,
        video_path: str,
        audio_path: str,
        output_path: str,
        narration_volume: float = 0.7,
        music_volume: float = 0.3
    ) -> str:
        """Mix background music with narration"""
        
        logger.info(f"Adding background music to video")
        
        # Volume filters for mixing
        filter_complex = f"[0:a]volume={narration_volume}[a1];[1:a]volume={music_volume}[a2];[a1][a2]amix=inputs=2:duration=first[a]"
        
        cmd = [
            self.ffmpeg_path,
            "-i", video_path,
            "-i", audio_path,
            "-filter_complex", filter_complex,
            "-map", "0:v",
            "-map", "[a]",
            "-c:v", "copy",
            "-c:a", "aac",
            "-shortest",
            "-y",
            output_path
        ]
        
        self._run_ffmpeg(cmd)
        return output_path

