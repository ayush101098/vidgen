import requests
import json
from typing import List, Dict, Optional
from src.utils.config import config
from src.utils.logger import get_logger
from src.utils.models import Script, ScriptSegment, SceneType
import re

logger = get_logger()

class ScriptGenerator:
    """Generates scripts using local Ollama LLM"""
    
    SYSTEM_PROMPTS = {
        "analytical": """You write calm, analytical scripts about complex topics.
Style guidelines:
- No hype, use first principles
- Include simple math/logical analogies
- Structure: Hook (10%) → Problem (30%) → Explanation (40%) → Solution (15%) → CTA (5%)
- Segment length: 2-3 sentences per segment
- Tone: Educational, measured, thoughtful""",
        
        "casual": """You write engaging, casual explainer scripts.
Style guidelines:
- Conversational tone
- Include relatable examples
- Structure: Hook → Story → Insight → Practical tip → CTA
- Keep segments concise and punchy
- Use natural transitions""",
        
        "educational": """You write structured educational scripts.
Style guidelines:
- Clear learning objectives
- Build concepts step by step
- Include definitions and examples
- Structure: Introduction → Main concepts → Real-world application → Summary → CTA
- Use proper terminology
- Make concepts accessible"""
    }
    
    def __init__(self):
        self.base_url = config.ollama.base_url
        self.model = config.ollama.model
        self.timeout = config.ollama.timeout
    
    def _call_ollama(self, prompt: str, system_prompt: str) -> str:
        """Call Ollama API with streaming response"""
        try:
            logger.info(f"Calling Ollama model: {self.model}")
            
            response = requests.post(
                f"{self.base_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "system": system_prompt,
                    "stream": False,
                    "temperature": 0.7,
                },
                timeout=self.timeout
            )
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "")
        
        except requests.exceptions.ConnectionError:
            logger.error(f"Cannot connect to Ollama at {self.base_url}. Make sure Ollama is running.")
            raise
        except Exception as e:
            logger.error(f"Error calling Ollama: {str(e)}")
            raise
    
    def generate_script(
        self, 
        topic: str, 
        template: str = "analytical",
        num_segments: int = 5
    ) -> Script:
        """Generate a structured script for the given topic"""
        
        system_prompt = self.SYSTEM_PROMPTS.get(template, self.SYSTEM_PROMPTS["analytical"])
        
        user_prompt = f"""Generate a {template} script about: "{topic}"

Requirements:
1. Create exactly {num_segments} segments
2. Each segment should be labeled with its type: [HOOK], [EXPLANATION], [EVIDENCE], or [CTA]
3. Format each segment as:
   [TYPE]
   Segment text here (2-3 sentences max)
   Duration: ~Xs
   
4. Make segments concise and impactful
5. Total script should be around 2-3 minutes (150-180 seconds)

Generate the script now:"""
        
        logger.info(f"Generating script for topic: {topic}")
        response = self._call_ollama(user_prompt, system_prompt)
        
        # Parse the response
        segments = self._parse_script_response(response, topic)
        
        # Calculate total duration
        total_duration = sum(seg.duration for seg in segments)
        
        script = Script(
            topic=topic,
            segments=segments,
            total_duration=total_duration,
            title=self._generate_title(topic),
            description=self._generate_description(topic)
        )
        
        logger.info(f"Generated script with {len(segments)} segments, total duration: {total_duration}s")
        return script
    
    def _parse_script_response(self, response: str, topic: str) -> List[ScriptSegment]:
        """Parse LLM response into structured segments"""
        segments = []
        
        # Split by type markers
        pattern = r'\[(HOOK|EXPLANATION|EVIDENCE|CTA)\](.*?)(?=\[|$)'
        matches = re.findall(pattern, response, re.DOTALL)
        
        if not matches:
            # Fallback: treat entire response as one segment
            logger.warning("Could not parse segments, creating single segment")
            segments.append(ScriptSegment(
                text=response.strip(),
                duration=30.0,
                scene_type=SceneType.EXPLANATION,
                emphasis_text=self._extract_emphasis_text(response)
            ))
            return segments
        
        for segment_type, text in matches:
            text = text.strip()
            if not text:
                continue
            
            # Extract duration from text
            duration = self._extract_duration(text, 30.0)
            
            # Clean text
            clean_text = re.sub(r'Duration:.*?s', '', text).strip()
            
            segments.append(ScriptSegment(
                text=clean_text,
                duration=duration,
                scene_type=SceneType[segment_type],
                emphasis_text=self._extract_emphasis_text(clean_text),
                clip_tags=self._extract_tags(segment_type, topic)
            ))
        
        return segments
    
    def _extract_duration(self, text: str, default: float = 30.0) -> float:
        """Extract duration from text like 'Duration: ~30s'"""
        match = re.search(r'Duration:\s*~?(\d+)', text)
        if match:
            return float(match.group(1))
        return default
    
    def _extract_emphasis_text(self, text: str) -> List[str]:
        """Extract key phrases for on-screen emphasis"""
        # Look for quoted or marked important phrases
        # For now, extract first few distinct noun phrases
        sentences = text.split('.')
        emphasis = []
        
        for sentence in sentences[:2]:  # First 2 sentences
            words = sentence.strip().split()
            if len(words) >= 3:
                # Get a few key phrases (3-5 words max)
                key_phrase = ' '.join(words[:5])
                if key_phrase not in emphasis:
                    emphasis.append(key_phrase)
        
        return emphasis[:3]  # Max 3 emphasis texts
    
    def _extract_tags(self, segment_type: str, topic: str) -> List[str]:
        """Generate visual tags for this segment"""
        base_tags = {
            "HOOK": ["attention", "opening", "hook"],
            "EXPLANATION": ["concept", "explanation", "logic"],
            "EVIDENCE": ["proof", "evidence", "data"],
            "CTA": ["action", "call-to-action", "conclusion"]
        }
        
        tags = base_tags.get(segment_type, [])
        
        # Add topic-based tags
        topic_words = topic.lower().split()[:2]
        tags.extend([w for w in topic_words if len(w) > 3])
        
        return tags
    
    def _generate_title(self, topic: str) -> str:
        """Generate a compelling title"""
        topic_words = topic.split()
        if len(topic_words) > 5:
            title = ' '.join(topic_words[:5]) + "..."
        else:
            title = topic
        
        return f"Understanding {title}"
    
    def _generate_description(self, topic: str) -> str:
        """Generate video description"""
        return f"An analytical exploration of: {topic}. Explore key concepts, evidence, and implications. 🔍"


class ScriptTemplateManager:
    """Manages script templates and hooks"""
    
    HOOK_TEMPLATES = [
        "Did you know that {fact}?",
        "Most people get {topic} wrong. Here's why.",
        "What if everything you knew about {topic} was backwards?",
        "The real reason {topic} matters: {reason}",
        "{question} The answer is more complex than you think.",
    ]
    
    CTA_TEMPLATES = [
        "Want to learn more about {topic}? Start with first principles.",
        "Understand these concepts deeply. They'll change how you see {topic}.",
        "Now you understand the hidden logic of {topic}.",
        "This is how {topic} actually works. Share this knowledge.",
    ]
    
    @staticmethod
    def expand_template(template: str, **kwargs) -> str:
        """Expand a template with given variables"""
        return template.format(**kwargs)

