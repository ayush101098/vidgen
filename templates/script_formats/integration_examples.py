#!/usr/bin/env python3
"""
Integration Examples: Using Script Templates in Your Video Pipeline
"""

import json
from pathlib import Path

# Import the template manager
from script_template_manager import ScriptTemplateManager


def example_1_basic_script_generation():
    """Example 1: Basic script generation for Quiet Alpha"""
    print("\n" + "="*80)
    print("EXAMPLE 1: Basic Script Generation")
    print("="*80)
    
    manager = ScriptTemplateManager()
    
    # Get channel config
    channel_config = manager.get_channel_config("quiet_alpha")
    print(f"\n✓ Using channel: {channel_config['channel_name']}")
    print(f"  Default templates: {channel_config['default_hook']} → {channel_config['default_body']} → {channel_config['default_cta']}")
    
    # Build script
    script = manager.build_script(
        channel="quiet_alpha",
        topic="Why Money Systems Fail",
        variables={
            "hook": {
                "claim": "Money systems are designed to concentrate wealth"
            },
            "body": {
                "problem_statement": "Those at the top extract value from the middle",
                "mechanism": "Creating rules that benefit them",
                "scenario": "Every financial transaction takes a cut"
            },
            "cta": {
                "key_takeaway": "Systems are architectured to win",
                "teaser": "Why central banks control your life"
            }
        }
    )
    
    print("\n✓ Script generated:")
    print(f"  Total duration: {script['metadata']['total_duration']}s")
    print(f"  Target words: {script['metadata']['target_word_count']}")
    print(f"  Tone: {script['metadata']['tone']}")
    
    return script


def example_2_custom_template_combination():
    """Example 2: Mix and match templates"""
    print("\n" + "="*80)
    print("EXAMPLE 2: Custom Template Combination")
    print("="*80)
    
    manager = ScriptTemplateManager()
    
    # Use Story hook + Comparison body + Question CTA
    print("\nCombination: Story Hook + Comparison Body + Question CTA")
    
    hook = manager.get_hook_template("story_hook")
    body = manager.get_body_template("comparison_contrast")
    cta = manager.get_cta_template("question_cta")
    
    print(f"✓ Hook: {hook['name']} ({hook['duration_seconds']}s)")
    print(f"✓ Body: {body['name']} ({body['duration_seconds']}s)")
    print(f"✓ CTA: {cta['name']} ({cta['duration_seconds']}s)")
    
    total_duration = hook['duration_seconds'] + body['duration_seconds'] + cta['duration_seconds']
    print(f"\n✓ Total duration: {total_duration}s")
    
    return {"hook": hook, "body": body, "cta": cta}


def example_3_keyword_extraction():
    """Example 3: Extract and emphasize keywords"""
    print("\n" + "="*80)
    print("EXAMPLE 3: Keyword Extraction & Emphasis Planning")
    print("="*80)
    
    manager = ScriptTemplateManager()
    
    # Sample script
    sample_script = """
    Betting companies make money even when individual players win bets. 
    This affects all gamblers because the deck is structurally stacked. 
    Here's what happens: they set odds based on volume, not individual outcomes. 
    They're not predicting results; they're managing risk across thousands of bets. 
    That's why even losing players make them rich.
    """
    
    print("\nSample script:")
    print(sample_script)
    
    # Extract keywords
    keywords = manager.extract_emphasis_keywords(sample_script, segment_type="body_segments")
    print(f"\n✓ Keywords found: {keywords}")
    
    # Generate emphasis plan
    plan = manager.generate_emphasis_plan(sample_script)
    print(f"\n✓ Emphasis plan generated:")
    for item in plan["recommended_plan"][:3]:
        print(f"  • '{item['keyword']}' → {item['technique']} (weight: {item['weight']})")
    
    return plan


def example_4_multi_channel_generation():
    """Example 4: Generate scripts for different channels"""
    print("\n" + "="*80)
    print("EXAMPLE 4: Multi-Channel Script Generation")
    print("="*80)
    
    manager = ScriptTemplateManager()
    topic = "How Systems Concentrate Power"
    
    for channel in ["quiet_alpha", "story_driven", "controversy"]:
        config = manager.get_channel_config(channel)
        print(f"\n✓ {config['channel_name']}:")
        print(f"  Tone: {config['tone']}")
        print(f"  Templates: {config['default_hook']} → {config['default_body']} → {config['default_cta']}")
        print(f"  Duration: {config['target_duration']}s")


def example_5_emphasis_profiles():
    """Example 5: Use different emphasis profiles"""
    print("\n" + "="*80)
    print("EXAMPLE 5: Emphasis Profiles")
    print("="*80)
    
    manager = ScriptTemplateManager()
    profiles = manager.config["script_format_config"]["emphasis_profiles"]
    
    for profile_name, profile_config in profiles.items():
        print(f"\n✓ {profile_name}:")
        print(f"  Description: {profile_config['description']}")
        print(f"  Keyword density: {profile_config['keyword_density']}")
        print(f"  Pause frequency: {profile_config['pause_frequency']}")
        print(f"  Volume changes: {profile_config['volume_changes']}")
        print(f"  Emotional weight: {profile_config['emotional_weight']}")


def example_6_json_export():
    """Example 6: Export scripts as JSON"""
    print("\n" + "="*80)
    print("EXAMPLE 6: Export Scripts as JSON")
    print("="*80)
    
    manager = ScriptTemplateManager()
    
    script = manager.build_script(
        channel="quiet_alpha",
        topic="Financial Systems",
        variables={
            "hook": {"claim": "Systems are designed"},
            "body": {"problem_statement": "The issue"},
            "cta": {"key_takeaway": "The lesson"}
        }
    )
    
    # Export to JSON
    output_file = Path("/tmp/generated_script.json")
    with open(output_file, 'w') as f:
        json.dump(script, f, indent=2)
    
    print(f"\n✓ Script exported to: {output_file}")
    print(f"✓ File size: {output_file.stat().st_size} bytes")


def example_7_template_customization():
    """Example 7: Customize templates for your content"""
    print("\n" + "="*80)
    print("EXAMPLE 7: Template Customization")
    print("="*80)
    
    manager = ScriptTemplateManager()
    
    print("\n✓ Hook template: bold_claim_hook")
    hook = manager.get_hook_template("bold_claim_hook")
    print(f"  Pattern: {hook['pattern']}")
    print(f"  Variables needed: {list(hook['variables'].keys())}")
    print(f"  Emphasis keywords: {hook['emphasis_keywords']}")
    
    print("\n✓ Body template: problem_explanation_example")
    body = manager.get_body_template("problem_explanation_example")
    print(f"  Segments: {[s['segment'] for s in body['structure']]}")
    print(f"  Variables needed: {list(body['example'].keys())}")
    
    print("\n✓ CTA template: subscribe_cta")
    cta = manager.get_cta_template("subscribe_cta")
    print(f"  Elements: {[s['element'] for s in cta['structure']]}")
    print(f"  Variables needed: {list(cta['example'].keys())}")


def example_8_quality_validation():
    """Example 8: Validate script quality"""
    print("\n" + "="*80)
    print("EXAMPLE 8: Quality Validation")
    print("="*80)
    
    manager = ScriptTemplateManager()
    config = manager.config["script_format_config"]["quality_checklist"]
    
    print("\n✓ Quality Checklist:")
    
    for section, items in config.items():
        print(f"\n  {section.upper()}:")
        for item in items:
            print(f"    □ {item}")


def example_9_real_world_scenario():
    """Example 9: Real-world scenario - Full video generation"""
    print("\n" + "="*80)
    print("EXAMPLE 9: Real-World Scenario - Video Generation")
    print("="*80)
    
    manager = ScriptTemplateManager()
    
    # Scenario: Create video for Quiet Alpha about betting systems
    print("\n📝 Scenario: Create Quiet Alpha video about betting systems")
    
    # Step 1: Get channel defaults
    channel_config = manager.get_channel_config("quiet_alpha")
    print(f"\n✓ Step 1: Channel config loaded")
    
    # Step 2: Define content variables
    variables = {
        "hook": {
            "claim": "The house doesn't cheat—it's mathematically designed to win"
        },
        "body": {
            "problem_statement": "Most people think betting is about luck",
            "who_affected": "all gamblers",
            "why_matters": "structure beats luck every time",
            "mechanism": "odds are set based on betting volume",
            "scenario": "In a 50/50 bet with 1000 participants, company keeps a cut from both sides",
            "key_observation": "regardless of outcome, company profits",
            "lesson": "it's not who's right, it's about the system"
        },
        "cta": {
            "key_takeaway": "systems are designed to concentrate wealth",
            "action_verb": "subscribe",
            "what_covered": "how systems win",
            "teaser": "How central banks designed their own version"
        }
    }
    print(f"✓ Step 2: Content variables defined")
    
    # Step 3: Build script
    script = manager.build_script(
        channel="quiet_alpha",
        topic="Why Betting Companies Win Structurally",
        variables=variables
    )
    print(f"✓ Step 3: Script generated ({script['metadata']['total_duration']}s)")
    
    # Step 4: Extract keywords
    full_script = script["body"]["example"]["full"]
    plan = manager.generate_emphasis_plan(full_script)
    print(f"✓ Step 4: Emphasis plan generated ({len(plan['recommended_plan'])} keywords)")
    
    # Step 5: Prepare for TTS
    print(f"\n✓ Step 5: Ready for Text-to-Speech")
    print(f"  Hook: ~40 words")
    print(f"  Body: ~150 words")
    print(f"  CTA: ~75 words")
    print(f"  Total: ~265 words")
    
    # Step 6: Output summary
    print(f"\n✓ Step 6: Ready for video pipeline")
    print(f"  Script duration: {script['metadata']['total_duration']}s")
    print(f"  Tone: {script['metadata']['tone']}")
    print(f"  Emphasis profile: {script['metadata']['emphasis_profile']}")
    
    return script


def main():
    """Run all examples"""
    print("\n" + "="*80)
    print("🎬 VIDEO SCRIPT TEMPLATE SYSTEM - INTEGRATION EXAMPLES")
    print("="*80)
    
    example_1_basic_script_generation()
    example_2_custom_template_combination()
    example_3_keyword_extraction()
    example_4_multi_channel_generation()
    example_5_emphasis_profiles()
    example_6_json_export()
    example_7_template_customization()
    example_8_quality_validation()
    example_9_real_world_scenario()
    
    print("\n" + "="*80)
    print("✅ ALL EXAMPLES COMPLETED")
    print("="*80)
    print("\nNext steps:")
    print("  1. Review the examples above")
    print("  2. Read /templates/script_formats/README.md for details")
    print("  3. Check QUICK_REFERENCE.md for quick lookup")
    print("  4. Integrate ScriptTemplateManager into your video pipeline")
    print("  5. Start generating professional scripts!")


if __name__ == "__main__":
    main()
