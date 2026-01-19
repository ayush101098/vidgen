import os
import numpy as np
from pathlib import Path
from typing import List, Tuple
from scipy.io.wavfile import write
from TTS.api import TTS
from src.utils.config import config
from src.utils.logger import get_logger
from src.utils.models import AudioSegment

logger = get_logger()

class VoiceGenerator:
    """Generates voice narration using Coqui TTS (completely free)"""
    
    def __init__(self):
        self.device = config.tts.device
        self.sample_rate = config.tts.sample_rate
        self.silence_duration_ms = config.tts.silence_duration_ms
        self.model = None
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize TTS model"""
        try:
            logger.info(f"Initializing TTS model: {config.tts.model} on device: {self.device}")
            
            # This will download the model on first run
            self.model = TTS(
                model_name=config.tts.model,
                device=self.device,
                progress_bar=True,
                gpu=self.device == "cuda"
            )
            logger.info("TTS model initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize TTS model: {str(e)}")
            raise
    
    def generate_audio_segment(
        self, 
        text: str, 
        output_path: str,
        speaker: str = "p225"
    ) -> Tuple[str, float]:
        """
        Generate audio for a single text segment
        
        Args:
            text: Text to convert to speech
            output_path: Path to save the audio file
            speaker: Speaker/voice selection
            
        Returns:
            Tuple of (output_path, duration_in_seconds)
        """
        try:
            logger.info(f"Generating audio for segment: {text[:50]}...")
            
            # Generate speech
            self.model.tts_to_file(
                text=text,
                file_path=output_path,
                speaker=speaker,
                language="en"
            )
            
            # Calculate duration
            duration = self._get_audio_duration(output_path)
            logger.info(f"Generated audio: {output_path} (duration: {duration:.2f}s)")
            
            return output_path, duration
        
        except Exception as e:
            logger.error(f"Error generating audio: {str(e)}")
            raise
    
    def generate_audio_segments(
        self,
        segments: List[Tuple[int, str]],
        output_dir: str
    ) -> List[AudioSegment]:
        """
        Generate audio for multiple text segments
        
        Args:
            segments: List of (index, text) tuples
            output_dir: Directory to save audio files
            
        Returns:
            List of AudioSegment objects
        """
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        audio_segments = []
        
        for idx, text in segments:
            output_path = os.path.join(output_dir, f"segment_{idx:03d}.wav")
            
            audio_path, duration = self.generate_audio_segment(text, output_path)
            
            audio_segments.append(AudioSegment(
                segment_index=idx,
                audio_path=audio_path,
                duration=duration,
                text=text
            ))
        
        logger.info(f"Generated {len(audio_segments)} audio segments")
        return audio_segments
    
    def add_silence(
        self,
        audio_path: str,
        output_path: str,
        silence_position: str = "end",
        duration_ms: int = None
    ) -> str:
        """
        Add silence to audio file for better pacing
        
        Args:
            audio_path: Path to input audio
            output_path: Path to save output audio
            silence_position: "start", "end", or "both"
            duration_ms: Duration of silence (uses config default if None)
            
        Returns:
            Path to output audio file
        """
        if duration_ms is None:
            duration_ms = self.silence_duration_ms
        
        try:
            logger.info(f"Adding silence ({duration_ms}ms) to {audio_path}")
            
            # Load audio
            import soundfile as sf
            audio, sr = sf.read(audio_path)
            
            # Calculate samples needed for silence
            silence_samples = int(sr * duration_ms / 1000)
            silence = np.zeros(silence_samples)
            
            # Add silence
            if silence_position == "start":
                audio = np.concatenate([silence, audio])
            elif silence_position == "end":
                audio = np.concatenate([audio, silence])
            elif silence_position == "both":
                audio = np.concatenate([silence, audio, silence])
            
            # Save
            sf.write(output_path, audio, sr)
            logger.info(f"Saved audio with silence to {output_path}")
            
            return output_path
        
        except ImportError:
            logger.warning("soundfile not installed, using scipy for audio manipulation")
            return self._add_silence_scipy(audio_path, output_path, silence_position, duration_ms)
    
    def _add_silence_scipy(
        self,
        audio_path: str,
        output_path: str,
        silence_position: str,
        duration_ms: int
    ) -> str:
        """Fallback using scipy for audio manipulation"""
        from scipy.io.wavfile import read, write
        
        sr, audio = read(audio_path)
        silence_samples = int(sr * duration_ms / 1000)
        silence = np.zeros(silence_samples, dtype=audio.dtype)
        
        if silence_position == "start":
            audio = np.concatenate([silence, audio])
        elif silence_position == "end":
            audio = np.concatenate([audio, silence])
        elif silence_position == "both":
            audio = np.concatenate([silence, audio, silence])
        
        write(output_path, sr, audio.astype(np.int16))
        return output_path
    
    def _get_audio_duration(self, audio_path: str) -> float:
        """Get duration of audio file in seconds"""
        try:
            import soundfile as sf
            _, sr = sf.read(audio_path)
            return len(_) / sr
        except ImportError:
            from scipy.io.wavfile import read
            sr, audio = read(audio_path)
            return len(audio) / sr
    
    def create_silence(self, duration_ms: int, output_path: str) -> str:
        """Create a silent audio file"""
        try:
            logger.info(f"Creating {duration_ms}ms silence file")
            
            samples = int(self.sample_rate * duration_ms / 1000)
            silence = np.zeros(samples, dtype=np.float32)
            
            from scipy.io.wavfile import write
            write(output_path, self.sample_rate, silence.astype(np.int16))
            
            logger.info(f"Created silence file: {output_path}")
            return output_path
        
        except Exception as e:
            logger.error(f"Error creating silence: {str(e)}")
            raise
    
    def concatenate_audio_segments(
        self,
        audio_paths: List[str],
        output_path: str,
        add_silence_between: bool = True
    ) -> Tuple[str, float]:
        """
        Concatenate multiple audio files with optional silence between them
        
        Args:
            audio_paths: List of paths to audio files
            output_path: Path to save concatenated audio
            add_silence_between: Add silence between segments
            
        Returns:
            Tuple of (output_path, total_duration)
        """
        try:
            from scipy.io.wavfile import read, write
            
            logger.info(f"Concatenating {len(audio_paths)} audio segments")
            
            all_audio = []
            sr = None
            
            for audio_path in audio_paths:
                audio_sr, audio_data = read(audio_path)
                if sr is None:
                    sr = audio_sr
                
                all_audio.append(audio_data)
                
                # Add silence between segments
                if add_silence_between and audio_path != audio_paths[-1]:
                    silence_samples = int(sr * self.silence_duration_ms / 1000)
                    silence = np.zeros(silence_samples, dtype=audio_data.dtype)
                    all_audio.append(silence)
            
            # Concatenate all
            concatenated = np.concatenate(all_audio)
            
            # Save
            write(output_path, sr, concatenated.astype(np.int16))
            
            duration = len(concatenated) / sr
            logger.info(f"Concatenated audio saved to {output_path} (duration: {duration:.2f}s)")
            
            return output_path, duration
        
        except Exception as e:
            logger.error(f"Error concatenating audio: {str(e)}")
            raise

