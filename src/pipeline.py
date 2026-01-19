import os
import json
from pathlib import Path
from typing import List, Optional
from datetime import datetime

from src.layers.script_generator import ScriptGenerator
from src.layers.voice_generator import VoiceGenerator
from src.layers.visual_generator import VisualAssembler
from src.layers.video_assembler import FFmpegAssembler
from src.utils.config import config
from src.utils.logger import get_logger
from src.utils.models import (
    GenerationConfig, Script, VideoProject, VideoScene,
    AudioSegment, VisualClip
)

logger = get_logger()

class VideoGenerationPipeline:
    """Main orchestration pipeline for video generation"""
    
    def __init__(self):
        self.script_generator = ScriptGenerator()
        self.voice_generator = VoiceGenerator()
        self.visual_assembler = VisualAssembler()
        self.ffmpeg_assembler = FFmpegAssembler()
        
        # Create output subdirectory for this session
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.session_dir = config.paths.output_dir / timestamp
        self.session_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"VideoGenerationPipeline initialized. Session: {self.session_dir}")
    
    def generate(self, config: GenerationConfig) -> str:
        """
        Main pipeline: Generate complete video from topic
        
        Topic → Script → Voice → Visuals → Assembly → Video
        
        Args:
            config: Generation configuration
            
        Returns:
            Path to output video file
        """
        
        try:
            logger.info(f"Starting video generation for: {config.topic}")
            
            # Step 1: Generate Script
            logger.info("STEP 1: Generating script...")
            script = self._generate_script(config.topic, config.script_template)
            
            # Step 2: Generate Voice
            logger.info("STEP 2: Generating voice narration...")
            audio_segments = self._generate_audio(script)
            
            # Step 3: Generate Visuals
            logger.info("STEP 3: Generating visuals...")
            scenes = self._generate_visuals(script, audio_segments)
            
            # Step 4: Assemble Video
            logger.info("STEP 4: Assembling video...")
            output_path = self._assemble_video(script, audio_segments, scenes)
            
            logger.info(f"✓ Video generation complete: {output_path}")
            return output_path
        
        except Exception as e:
            logger.error(f"Pipeline error: {str(e)}", exc_info=True)
            raise
    
    def _generate_script(self, topic: str, template: str) -> Script:
        """Generate script for topic"""
        
        script = self.script_generator.generate_script(
            topic=topic,
            template=template,
            num_segments=5
        )
        
        # Save script to file
        script_path = self.session_dir / "script.json"
        with open(script_path, 'w') as f:
            f.write(script.model_dump_json(indent=2))
        
        logger.info(f"Script saved: {script_path}")
        return script
    
    def _generate_audio(self, script: Script) -> List[AudioSegment]:
        """Generate voice narration for script"""
        
        audio_dir = self.session_dir / "audio"
        audio_dir.mkdir(exist_ok=True)
        
        segments_with_text = [
            (idx, segment.text)
            for idx, segment in enumerate(script.segments)
        ]
        
        audio_segments = self.voice_generator.generate_audio_segments(
            segments_with_text,
            str(audio_dir)
        )
        
        # Add silence padding to last segment
        if audio_segments:
            last_audio = audio_segments[-1]
            silence_path = audio_dir / f"segment_{len(audio_segments):03d}_with_silence.wav"
            
            self.voice_generator.add_silence(
                last_audio.audio_path,
                str(silence_path),
                silence_position="end",
                duration_ms=500
            )
            
            last_audio.audio_path = str(silence_path)
        
        # Save audio manifest
        audio_manifest = audio_dir / "manifest.json"
        with open(audio_manifest, 'w') as f:
            json.dump(
                [seg.model_dump() for seg in audio_segments],
                f,
                indent=2
            )
        
        logger.info(f"Audio generated: {len(audio_segments)} segments")
        return audio_segments
    
    def _generate_visuals(
        self,
        script: Script,
        audio_segments: List[AudioSegment]
    ) -> List[VideoScene]:
        """Generate visuals for each scene"""
        
        visuals_dir = self.session_dir / "visuals"
        visuals_dir.mkdir(exist_ok=True)
        
        scenes = []
        
        for idx, (segment, audio) in enumerate(zip(script.segments, audio_segments)):
            
            logger.info(f"Generating visuals for scene {idx + 1}/{len(script.segments)}")
            
            # Get visual clips
            clips = self.visual_assembler.generate_visuals_for_segment(
                segment_text=segment.text,
                scene_type=segment.scene_type.value,
                clip_tags=segment.clip_tags or [],
                duration=audio.duration
            )
            
            scene = VideoScene(
                segment_index=idx,
                text=segment.text,
                audio_path=audio.audio_path,
                visual_clips=clips,
                emphasis_text=segment.emphasis_text,
                duration=audio.duration
            )
            
            scenes.append(scene)
        
        # Save scenes manifest
        scenes_manifest = visuals_dir / "manifest.json"
        with open(scenes_manifest, 'w') as f:
            json.dump(
                [scene.model_dump() for scene in scenes],
                f,
                indent=2,
                default=str
            )
        
        logger.info(f"Visuals generated: {len(scenes)} scenes")
        return scenes
    
    def _assemble_video(
        self,
        script: Script,
        audio_segments: List[AudioSegment],
        scenes: List[VideoScene]
    ) -> str:
        """Assemble video from components"""
        
        # Step 1: Concatenate all audio segments
        logger.info("Concatenating audio segments...")
        full_audio_path = self.session_dir / "full_narration.wav"
        
        audio_paths = [seg.audio_path for seg in audio_segments]
        
        self.voice_generator.concatenate_audio_segments(
            audio_paths,
            str(full_audio_path),
            add_silence_between=False
        )
        
        # Step 2: Create video clips from images
        logger.info("Creating video clips from visuals...")
        video_clips = []
        
        for scene in scenes:
            for clip in scene.visual_clips:
                if clip.path.endswith(('.png', '.jpg', '.jpeg')):
                    # Convert image to video
                    video_path = self.session_dir / f"clip_{len(video_clips):03d}.mp4"
                    
                    self.ffmpeg_assembler.create_image_video(
                        clip.path,
                        clip.duration,
                        str(video_path)
                    )
                    
                    video_clips.append({
                        'path': str(video_path),
                        'duration': clip.duration
                    })
                else:
                    # Already a video
                    video_clips.append({
                        'path': clip.path,
                        'duration': clip.duration
                    })
        
        # Step 3: Concatenate all video clips
        logger.info("Concatenating video clips...")
        if video_clips:
            video_paths = [clip['path'] for clip in video_clips]
            base_video_path = self.session_dir / "base_video.mp4"
            
            self.ffmpeg_assembler.concat_videos(
                video_paths,
                str(base_video_path)
            )
        else:
            # Fallback: create video from audio
            logger.warning("No video clips available, creating from audio alone")
            from src.layers.visual_generator import GenerativeVisualGenerator
            
            fallback_image = GenerativeVisualGenerator.create_text_overlay_image(
                f"Exploring: {script.topic}",
                output_path=str(self.session_dir / "fallback_bg.png")
            )
            
            base_video_path = self.session_dir / "base_video.mp4"
            duration = sum(seg.duration for seg in audio_segments)
            
            self.ffmpeg_assembler.create_image_video(
                fallback_image,
                duration,
                str(base_video_path)
            )
        
        # Step 4: Compose final video with audio
        logger.info("Composing final video...")
        final_output = self.session_dir / f"final_video.mp4"
        
        # Prepare text overlays
        text_overlays = []
        current_time = 0
        
        for scene in scenes:
            if scene.emphasis_text:
                text_overlays.append({
                    'text': scene.emphasis_text[0] if scene.emphasis_text else '',
                    'start_time': current_time,
                    'end_time': current_time + scene.duration
                })
            current_time += scene.duration
        
        # Assemble with audio
        final_video = self.ffmpeg_assembler.assemble_video(
            audio_path=str(full_audio_path),
            clips=video_clips if video_clips else [],
            text_overlays=text_overlays,
            output_path=str(final_output)
        )
        
        # Step 5: Add fade transitions
        logger.info("Adding effects...")
        final_with_effects = self.session_dir / "final_with_effects.mp4"
        
        self.ffmpeg_assembler.add_fade_transition(
            final_video,
            str(final_with_effects),
            fade_duration=0.5
        )
        
        # Save project metadata
        logger.info("Saving project metadata...")
        project = VideoProject(
            topic=script.topic,
            script=script,
            audio_segments=audio_segments,
            scenes=scenes,
            output_path=str(final_with_effects)
        )
        
        metadata_path = self.session_dir / "project.json"
        with open(metadata_path, 'w') as f:
            json.dump(
                project.model_dump(),
                f,
                indent=2,
                default=str
            )
        
        logger.info(f"Project metadata saved: {metadata_path}")
        
        return str(final_with_effects)
    
    def get_session_summary(self) -> dict:
        """Get summary of current session"""
        return {
            "session_dir": str(self.session_dir),
            "output_files": [
                str(f.relative_to(self.session_dir))
                for f in self.session_dir.glob("*")
            ]
        }
