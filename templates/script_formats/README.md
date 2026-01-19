# 🎬 VIDEO SCRIPT TEMPLATE SYSTEM

Complete, swappable JSON templates for professional YouTube video scripts.

## 📁 File Structure

```
/templates/script_formats/
├── hooks.json                      # Hook templates (5 different types)
├── body_segments.json              # Body segment templates (3 types)
├── cta_endings.json                # CTA templates (5 different types)
├── emphasis_keywords.json          # Keyword extraction & emphasis techniques
├── config.json                     # Main configuration & channel profiles
├── script_template_manager.py      # Python utility for template management
└── README.md                       # This file
```

## 🎯 Quick Start

### 1. Basic Usage

```python
from script_template_manager import ScriptTemplateManager

# Initialize manager
manager = ScriptTemplateManager()

# Get channel configuration
config = manager.get_channel_config("quiet_alpha")

# Get specific templates
hook = manager.get_hook_template("bold_claim_hook")
body = manager.get_body_template("problem_explanation_example")
cta = manager.get_cta_template("subscribe_cta")
```

### 2. Build Complete Script

```python
script = manager.build_script(
    channel="quiet_alpha",
    topic="Why betting companies win structurally",
    variables={
        "hook": {
            "claim": "Money systems fail by design, not by accident"
        },
        "body": {
            "problem_statement": "Betting companies make money even when individual players win",
            "mechanism": "They set odds based on volume, not individual outcomes",
            "scenario": "1000 bets, 500 heads, 500 tails, company keeps 10% cut"
        },
        "cta": {
            "key_takeaway": "Systems are designed to concentrate wealth",
            "teaser": "Why central banks control your life"
        }
    }
)

print(script)
```

### 3. Extract Emphasis Keywords

```python
keywords = manager.extract_emphasis_keywords(script_text, segment_type="body")

plan = manager.generate_emphasis_plan(script_text)
print(plan["recommended_plan"])
```

## 📋 Template Types

### Hooks (5 Types)

Grab attention in the first 5 seconds:

1. **Question Hook** - Opens with an intriguing question
   - Best for: Curiosity-driven audiences
   - Pattern: "question → intriguing fact → transition"
   - Example: "Did you know betting companies make money even when you win?"

2. **Stat Hook** - Opens with shocking statistics
   - Best for: Data-driven content
   - Pattern: "shocking stat → context → hook"
   - Example: "97% of people lose money at casinos..."

3. **Story Hook** - Opens with relatable narrative
   - Best for: Personal, emotional content
   - Pattern: "character → situation → revelation"
   - Example: "John thought he understood betting. Then he lost everything."

4. **Bold Claim Hook** - Opens with controversial statement
   - Best for: Contrarian content
   - Pattern: "claim → evidence tease → transition"
   - Example: "Money systems fail by design, not by accident."

5. **Contradiction Hook** - Opens with belief vs. reality
   - Best for: Debunking myths
   - Pattern: "false belief → truth → impact"
   - Example: "You've been told the house cheats. But actually..."

### Body Segments (3 Types)

Deliver main content (30-50 seconds):

1. **Problem → Explanation → Example**
   - 8s Problem: Identify the issue
   - 12s Explanation: Explain how it works
   - 10s Example: Illustrate with case
   - Total: ~30s, ~150 words

2. **Comparison/Contrast**
   - 7s: What most people think
   - 8s: The actual reality
   - 10s: Why it matters
   - Total: ~25s, ~125 words

3. **Build-Up (Layered)**
   - Layer 1: Foundation fact
   - Layer 2: Add complexity 1
   - Layer 3: Add complexity 2
   - Layer 4: Final insight
   - Total: ~20s, ~100 words

### CTA Endings (5 Types)

End with action (10-15 seconds):

1. **Subscribe CTA** - Educational, audience building
   - "Subscribe to see more. I break down systems every week."

2. **Question CTA** - Community engagement
   - "Comment below with your thoughts."

3. **Action CTA** - Direct behavior
   - "Start questioning systems today."

4. **Controversy CTA** - Community of believers
   - "Comment if you see it too. Subscribe for more truth."

5. **Soft Reminder** - Non-pushy engagement
   - "Thanks for watching. Your attention means a lot."

## 🎨 Emphasis Keywords & Techniques

### Keyword Categories

Extract keywords automatically:
- **Hooks**: question, intriguing, reveal, curiosity, secret
- **Body**: mechanism, structure, data, proof, pattern
- **Emotional**: urgency, empowerment, fear, hope
- **CTA**: subscribe, comment, action, share

### Emphasis Techniques

Apply emotional weight:

| Technique | Duration | Weight | Best For |
|-----------|----------|--------|----------|
| Pause | 0.5-1s | High | After important statements |
| Repetition | 2x | Medium | Key concepts |
| Contrast | paired | High | False vs. true |
| Volume Change | varies | High | Key moments |
| Silence | 0.5s | High | Before reveals |

## 🔧 Customization

### Swap Hook
```json
{
  "channel": "quiet_alpha",
  "default_hook": "stat_hook"  // Changed from "bold_claim_hook"
}
```

### Swap Body Segment
```json
{
  "channel": "quiet_alpha",
  "default_body": "build_up"  // Changed from "problem_explanation_example"
}
```

### Swap CTA
```json
{
  "channel": "quiet_alpha",
  "default_cta": "controversy_cta"  // Changed from "subscribe_cta"
}
```

### Custom Channel
```json
{
  "my_channel": {
    "channel_name": "My Channel",
    "category": "educational_financial",
    "default_hook": "question_hook",
    "default_body": "comparison_contrast",
    "default_cta": "action_cta",
    "target_duration": 480,
    "target_word_count": 350,
    "tone": "your custom tone",
    "emphasis_profile": "high_stakes_education"
  }
}
```

## 📊 Emphasis Profiles

Pre-configured emphasis settings:

### High Stakes Education
For serious, important information
- Keyword density: HIGH
- Pause frequency: HIGH
- Volume changes: MODERATE
- Emotional weight: HIGH

### Emotional Narrative
For story-driven, personal content
- Keyword density: MEDIUM
- Pause frequency: MEDIUM
- Volume changes: HIGH
- Emotional weight: HIGH

### High Tension Reveal
For controversial or surprising content
- Keyword density: HIGH
- Pause frequency: VERY HIGH
- Volume changes: HIGH
- Emotional weight: VERY HIGH

### Soft Engaging
For casual, fun content
- Keyword density: LOW
- Pause frequency: LOW
- Volume changes: LOW
- Emotional weight: LOW

## 📝 Variables Reference

### Hook Variables
```python
hook_variables = {
    "question": "engaging opening question",
    "pause": "silence duration",
    "percentage": "statistical number",
    "claim": "bold statement",
    "false_belief": "common misconception",
    "reality": "true fact"
}
```

### Body Variables
```python
body_variables = {
    "problem_statement": "the issue",
    "who_affected": "target audience",
    "why_matters": "importance",
    "mechanism": "how it works",
    "deeper_insight": "advanced concept",
    "consequence": "impact",
    "scenario": "concrete example",
    "key_observation": "what to notice",
    "lesson": "takeaway"
}
```

### CTA Variables
```python
cta_variables = {
    "key_takeaway": "main lesson",
    "topic": "subject area",
    "action_verb": "subscribe/comment/share",
    "what_covered": "content themes",
    "teaser": "next video hint",
    "action_suggestion": "specific action",
    "call_to_action": "how to engage"
}
```

## ✅ Quality Checklist

### Hook Quality
- [ ] First 5 seconds grab attention
- [ ] Contains curiosity gap or intrigue
- [ ] Leads naturally to body
- [ ] Matches channel tone

### Body Quality
- [ ] Clear problem identification
- [ ] Logical explanation flow
- [ ] Concrete example or data
- [ ] Matches target duration

### CTA Quality
- [ ] Clear call to action
- [ ] Reinforces main message
- [ ] Matches channel goals
- [ ] Appropriate urgency level

### Keywords Quality
- [ ] 3-7 keywords per segment
- [ ] Evenly spaced (not clustered)
- [ ] Matched with emphasis technique
- [ ] Aligned with channel tone

## 🎬 Integration with Video Pipeline

### In Your Video Generation Script

```python
from templates.script_formats.script_template_manager import ScriptTemplateManager

class VideoGenerator:
    def __init__(self):
        self.template_manager = ScriptTemplateManager()
    
    def generate_script(self, channel, topic, variables):
        # Build script from templates
        script = self.template_manager.build_script(
            channel=channel,
            topic=topic,
            variables=variables
        )
        
        # Extract emphasis keywords
        emphasis_plan = self.template_manager.generate_emphasis_plan(
            script["body"]["example"]["full"]
        )
        
        return {
            "script": script,
            "emphasis_plan": emphasis_plan
        }
```

## 🚀 Python API

```python
manager = ScriptTemplateManager()

# Get available options
options = manager.get_available_options()

# Get channel config
config = manager.get_channel_config("quiet_alpha")

# Get specific templates
hook = manager.get_hook_template("bold_claim_hook")
body = manager.get_body_template("problem_explanation_example")
cta = manager.get_cta_template("subscribe_cta")

# Build script
script = manager.build_script(channel, topic, variables)

# Extract keywords
keywords = manager.extract_emphasis_keywords(text, segment_type)

# Generate emphasis plan
plan = manager.generate_emphasis_plan(script_text)
```

## 📚 Example: Complete Script

Using "quiet_alpha" channel for "Why Money Systems Fail":

**Hook (5s)**
"I'm going to tell you something most people will never understand. Money systems fail by design, not by accident. Stay with me."

**Body (35s)**
"Money systems are designed to concentrate wealth. This affects everyone because the structure is intentional. Here's what happens: those at the top create rules that extract value from the middle and bottom. They're not hiding anything; the system is transparent—just deliberately structured to benefit them. For example, every financial transaction involves a middleman taking a cut. Notice how this applies to banks, exchanges, stock markets—everywhere money moves. This shows that wealth concentration isn't a bug; it's a feature."

**CTA (12s)**
"So here's what we learned: money systems are designed to concentrate wealth. It's not an accident; it's architecture. If this changed how you think about how money really works, subscribe to see more. I break down how systems are built to win every week. Next video: Why central banks actually control your entire life. You won't want to miss it."

**Total: ~52 seconds, ~400 words**

## 🎯 Next Steps

1. Run the demo: `python script_template_manager.py`
2. Integrate with your video pipeline
3. Test different template combinations
4. Create custom templates for your channel
5. Build library of proven scripts

---

Created: January 19, 2025
Version: 1.0
Location: /templates/script_formats/
