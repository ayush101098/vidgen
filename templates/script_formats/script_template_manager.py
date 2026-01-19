#!/usr/bin/env python3
"""
Script Template Manager
Loads and applies swappable script templates for video generation
"""

import json
from pathlib import Path
from typing import Dict, List, Optional
import re


class ScriptTemplateManager:
    """Manages video script templates with swappable configurations."""
    
    def __init__(self, template_dir: str = "/tmp/vidgen/templates/script_formats"):
        self.template_dir = Path(template_dir)
        self.config = self._load_json("config.json")
        self.hooks = self._load_json("hooks.json")
        self.body_segments = self._load_json("body_segments.json")
        self.cta_endings = self._load_json("cta_endings.json")
        self.emphasis_keywords = self._load_json("emphasis_keywords.json")
    
    def _load_json(self, filename: str) -> Dict:
        """Load JSON template file."""
        filepath = self.template_dir / filename
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Template file not found: {filepath}")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON in template file: {filepath}")
    
    def get_channel_config(self, channel_name: str) -> Dict:
        """Get default configuration for a channel."""
        channels = self.config["script_format_config"]["channels"]
        if channel_name not in channels:
            raise ValueError(f"Channel '{channel_name}' not found. Available: {list(channels.keys())}")
        return channels[channel_name]
    
    def get_hook_template(self, hook_type: str) -> Dict:
        """Get hook template by type."""
        if hook_type not in self.hooks["hooks"]:
            available = list(self.hooks["hooks"].keys())
            raise ValueError(f"Hook type '{hook_type}' not found. Available: {available}")
        return self.hooks["hooks"][hook_type]
    
    def get_body_template(self, body_type: str) -> Dict:
        """Get body segment template by type."""
        if body_type not in self.body_segments["body_segments"]:
            available = list(self.body_segments["body_segments"].keys())
            raise ValueError(f"Body type '{body_type}' not found. Available: {available}")
        return self.body_segments["body_segments"][body_type]
    
    def get_cta_template(self, cta_type: str) -> Dict:
        """Get CTA template by type."""
        if cta_type not in self.cta_endings["cta_endings"]:
            available = list(self.cta_endings["cta_endings"].keys())
            raise ValueError(f"CTA type '{cta_type}' not found. Available: {available}")
        return self.cta_endings["cta_endings"][cta_type]
    
    def build_script(self, channel: str, topic: str, variables: Dict) -> Dict:
        """Build complete script using templates."""
        channel_config = self.get_channel_config(channel)
        
        hook_template = self.get_hook_template(channel_config["default_hook"])
        body_template = self.get_body_template(channel_config["default_body"])
        cta_template = self.get_cta_template(channel_config["default_cta"])
        
        script_parts = {
            "channel": channel,
            "topic": topic,
            "hook": self._fill_template(hook_template, variables.get("hook", {})),
            "body": self._fill_template(body_template, variables.get("body", {})),
            "cta": self._fill_template(cta_template, variables.get("cta", {})),
            "metadata": {
                "total_duration": channel_config["target_duration"],
                "target_word_count": channel_config["target_word_count"],
                "tone": channel_config["tone"],
                "emphasis_profile": channel_config["emphasis_profile"]
            }
        }
        
        return script_parts
    
    def _fill_template(self, template: Dict, variables: Dict) -> Dict:
        """Fill template with variables."""
        result = template.copy()
        
        # Fill in examples if available
        if "examples" in template and template["examples"]:
            example = template["examples"][0]  # Use first example
            example_copy = example.copy()
            
            # Override with provided variables
            for key, value in variables.items():
                example_copy[key] = value
            
            # Rebuild full text if template exists
            if "template" in template and "full" in example_copy:
                # Format template with variables
                try:
                    formatted = template["template"].format(**example_copy)
                    example_copy["full"] = formatted
                except KeyError:
                    pass
            
            result["example"] = example_copy
        
        return result
    
    def extract_emphasis_keywords(self, script_text: str, segment_type: str = "body") -> List[str]:
        """Extract emphasis keywords from script."""
        keywords = []
        emphasis_categories = self.emphasis_keywords["emphasis_keywords"]["categories"]
        
        # Get relevant keyword categories
        if segment_type in emphasis_categories:
            categories = emphasis_categories[segment_type]
            for category_keywords in categories.values():
                for keyword in category_keywords:
                    if keyword.lower() in script_text.lower():
                        keywords.append(keyword)
        
        return keywords
    
    def generate_emphasis_plan(self, script_text: str) -> Dict:
        """Generate emphasis plan for script."""
        hook_keywords = self.extract_emphasis_keywords(script_text, "hooks")
        body_keywords = self.extract_emphasis_keywords(script_text, "body_segments")
        cta_keywords = self.extract_emphasis_keywords(script_text, "cta_specific")
        
        emphasis_techniques = self.emphasis_keywords["emphasis_keywords"]["emphasis_techniques"]
        
        plan = {
            "script": script_text,
            "keywords_found": {
                "hook": hook_keywords,
                "body": body_keywords,
                "cta": cta_keywords
            },
            "techniques_available": list(emphasis_techniques.keys()),
            "recommended_plan": []
        }
        
        # Assign techniques to keywords
        techniques = list(emphasis_techniques.keys())
        for i, keyword in enumerate(hook_keywords[:3]):
            technique = techniques[i % len(techniques)]
            plan["recommended_plan"].append({
                "keyword": keyword,
                "technique": technique,
                "weight": emphasis_techniques[technique]["emotional_weight"]
            })
        
        return plan
    
    def get_available_options(self) -> Dict:
        """Get all available template options."""
        return {
            "hooks": list(self.hooks["hooks"].keys()),
            "body_segments": list(self.body_segments["body_segments"].keys()),
            "cta_endings": list(self.cta_endings["cta_endings"].keys()),
            "channels": list(self.config["script_format_config"]["channels"].keys()),
            "emphasis_profiles": list(self.config["script_format_config"]["emphasis_profiles"].keys())
        }


def demo_template_system():
    """Demonstrate template system usage."""
    print("\n" + "="*80)
    print("🎬 VIDEO SCRIPT TEMPLATE SYSTEM DEMO")
    print("="*80)
    
    manager = ScriptTemplateManager()
    
    # Show available options
    print("\n📋 AVAILABLE OPTIONS:")
    options = manager.get_available_options()
    for category, items in options.items():
        print(f"\n{category.upper()}:")
        for item in items:
            print(f"  • {item}")
    
    # Build example script for Quiet Alpha
    print("\n" + "-"*80)
    print("🎯 EXAMPLE: Building script for Quiet Alpha channel")
    print("-"*80)
    
    channel_config = manager.get_channel_config("quiet_alpha")
    print(f"\nChannel Config:")
    print(f"  Default Hook: {channel_config['default_hook']}")
    print(f"  Default Body: {channel_config['default_body']}")
    print(f"  Default CTA: {channel_config['default_cta']}")
    print(f"  Tone: {channel_config['tone']}")
    print(f"  Target Duration: {channel_config['target_duration']}s")
    
    # Get templates
    print("\n" + "-"*80)
    print("HOOK TEMPLATE:")
    print("-"*80)
    hook_template = manager.get_hook_template("bold_claim_hook")
    print(f"Name: {hook_template['name']}")
    print(f"Pattern: {hook_template['pattern']}")
    print(f"Template: {hook_template['template']}")
    if hook_template['examples']:
        print(f"Example: {hook_template['examples'][0]['full']}")
    
    print("\n" + "-"*80)
    print("BODY TEMPLATE:")
    print("-"*80)
    body_template = manager.get_body_template("problem_explanation_example")
    print(f"Name: {body_template['name']}")
    print(f"Duration: {body_template['duration_seconds']}s")
    print(f"Structure: {[s['segment'] for s in body_template['structure']]}")
    if "example" in body_template:
        print(f"\nExample Full Text:")
        print(f"  {body_template['example']['full_segment']}")
    
    print("\n" + "-"*80)
    print("CTA TEMPLATE:")
    print("-"*80)
    cta_template = manager.get_cta_template("subscribe_cta")
    print(f"Name: {cta_template['name']}")
    print(f"Duration: {cta_template['duration_seconds']}s")
    print(f"Structure: {[s['element'] for s in cta_template['structure']]}")
    if "example" in cta_template:
        print(f"\nExample Full Text:")
        print(f"  {cta_template['example']['full']}")
    
    # Show emphasis keywords
    print("\n" + "-"*80)
    print("EMPHASIS KEYWORDS EXTRACTION:")
    print("-"*80)
    emphasis_keywords = manager.emphasis_keywords["emphasis_keywords"]["categories"]["body_segments"]
    print(f"Available categories: {list(emphasis_keywords.keys())}")
    print(f"\nProblem keywords: {emphasis_keywords['problem']}")
    print(f"Explanation keywords: {emphasis_keywords['explanation']}")
    print(f"Numbers keywords: {emphasis_keywords['numbers']}")
    
    print("\n" + "="*80)
    print("✅ TEMPLATE SYSTEM READY FOR USE")
    print("="*80)
    print("\nTo use in your video generation:")
    print("  1. Instantiate: manager = ScriptTemplateManager()")
    print("  2. Select channel: config = manager.get_channel_config('quiet_alpha')")
    print("  3. Build script: script = manager.build_script(...)")
    print("  4. Extract keywords: keywords = manager.extract_emphasis_keywords(...)")
    print("  5. Generate plan: plan = manager.generate_emphasis_plan(...)")


if __name__ == "__main__":
    demo_template_system()
