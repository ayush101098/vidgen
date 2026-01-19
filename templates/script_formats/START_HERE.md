# 🎯 START HERE - SCRIPT TEMPLATES MASTER GUIDE

**Location**: `/tmp/vidgen/templates/script_formats/`
**Total Files**: 11 | **Total Size**: 96 KB | **Status**: ✅ Production Ready

## 🚀 Choose Your Path

### ⚡ PATH 1: I Just Need Templates (5 min)
```
1. Open hooks.json
2. Open body_segments.json  
3. Open cta_endings.json
4. Copy templates you need
✓ Done: Ready to use manually
```

### 🎯 PATH 2: I Want to Code It (20 min)
```
1. Read: QUICK_REFERENCE.md (3 min)
2. Run: integration_examples.py (2 min)
3. Review: script_template_manager.py (5 min)
4. Build: Your first script (10 min)
✓ Done: Ready to integrate with code
```

### 🎓 PATH 3: Full System Mastery (1 hour)
```
1. Read: SUMMARY.md (10 min)
2. Read: README.md (20 min)
3. Review: All JSON files (15 min)
4. Run: integration_examples.py (5 min)
5. Build: Custom channel (10 min)
✓ Done: Complete understanding
```

---

## 📋 What's Inside

### JSON Templates (Use these directly)

| File | Contains | Use When |
|------|----------|----------|
| `hooks.json` | 5 hook types | Opening your video |
| `body_segments.json` | 3 body patterns | Main content |
| `cta_endings.json` | 5 CTA types | Closing/call-to-action |
| `emphasis_keywords.json` | 50+ keywords + techniques | Emphasis planning |
| `config.json` | Channels + config | Setup or customize |

### Python Code (Use in your projects)

| File | Purpose | Use When |
|------|---------|----------|
| `script_template_manager.py` | Template management | Programmatically generating scripts |
| `integration_examples.py` | 9 working examples | Learning integration patterns |

### Documentation (Read for understanding)

| File | Focus | Read Time | Best For |
|------|-------|-----------|----------|
| `README.md` | Complete system | 15 min | Deep learning |
| `QUICK_REFERENCE.md` | Quick lookup | 5 min | During development |
| `SUMMARY.md` | Overview | 10 min | Understanding features |
| `INDEX.md` | Navigation | Reference | Finding files |
| This file | Starting point | 3 min | Orientation |

---

## 🎬 Template Types Cheat Sheet

### HOOKS (First 5 Seconds - Choose ONE)

| Type | Pattern | Example | Best For |
|------|---------|---------|----------|
| **Question** | Question + reveal | "Did you know betting companies profit even when you lose?" | Curiosity |
| **Stat** | Statistic + context | "97% of people lose at casinos" | Data-driven |
| **Story** | Character + conflict | "John lost everything because..." | Personal |
| **Bold Claim** | Statement + proof | "Systems fail by design, not accident" | Contrarian |
| **Contradiction** | Myth vs truth | "You've been told X. Actually..." | Debunking |

### BODY SEGMENTS (Main Content - Choose ONE)

| Type | Structure | Duration | Example |
|------|-----------|----------|---------|
| **Problem→Explanation→Example** | 3 parts | 30s (~150w) | Classic structure |
| **Comparison/Contrast** | Belief vs reality | 25s (~125w) | Compare approaches |
| **Build-Up** | 4 layers | 20s (~100w) | Progressive complexity |

### CTA ENDINGS (Close - Choose ONE)

| Type | Purpose | Example | Best For |
|------|---------|---------|----------|
| **Subscribe** | Build audience | "Subscribe for more" | Educational |
| **Question** | Engagement | "Comment your thoughts" | Community |
| **Action** | Direct behavior | "Start today" | Direct call |
| **Controversy** | Community | "Comment if you agree" | Bold content |
| **Soft** | Gentle | "Thanks for watching" | Friendly |

---

## 💻 Code Quick Start

### Install
```python
# No installation needed!
# Just copy script_template_manager.py to your project
```

### Basic Usage
```python
from script_template_manager import ScriptTemplateManager

# Load manager
manager = ScriptTemplateManager()

# See all options
options = manager.get_available_options()

# Build a script
script = manager.build_script(
    channel="quiet_alpha",
    topic="Why Money Systems Fail",
    variables={
        "hook": {"claim": "Systems are designed"},
        "body": {"problem_statement": "The issue"},
        "cta": {"key_takeaway": "The lesson"}
    }
)

# Extract keywords
plan = manager.generate_emphasis_plan(script_text)
```

### Available Methods
```python
manager.get_channel_config(channel)           # Get defaults
manager.get_hook_template(hook_type)          # Get hook
manager.get_body_template(body_type)          # Get body
manager.get_cta_template(cta_type)            # Get CTA
manager.build_script(channel, topic, vars)    # Build complete
manager.extract_emphasis_keywords(text, type) # Get keywords
manager.generate_emphasis_plan(text)          # Create emphasis map
manager.get_available_options()               # List all
```

---

## 📊 Channels Reference

### Quiet Alpha (Financial Education)
```json
{
  "default_hook": "bold_claim_hook",
  "default_body": "problem_explanation_example",
  "default_cta": "subscribe_cta",
  "tone": "analytical, calm, authoritative",
  "target_duration": 600,
  "target_word_count": 400
}
```

### Story Driven (Narrative Content)
```json
{
  "default_hook": "story_hook",
  "default_body": "comparison_contrast",
  "default_cta": "action_cta",
  "tone": "personal, engaging, relatable",
  "target_duration": 450,
  "target_word_count": 350
}
```

### Controversy (Contrarian Content)
```json
{
  "default_hook": "contradiction_hook",
  "default_body": "build_up",
  "default_cta": "controversy_cta",
  "tone": "questioning, investigative, bold",
  "target_duration": 540,
  "target_word_count": 380
}
```

---

## 🎯 Common Workflows

### Workflow 1: Generate Script in 5 Min
```
1. Choose channel
2. Get templates
3. Fill variables
4. Build script
✓ Export
```

### Workflow 2: Use in Video Pipeline
```
1. Load ScriptTemplateManager
2. Build script
3. Extract keywords
4. Send to TTS
5. Add to video
✓ Upload
```

### Workflow 3: Create Custom Channel
```
1. Copy channel profile in config.json
2. Change hook/body/CTA defaults
3. Adjust tone and duration
4. Test with build_script()
✓ Ready to use
```

---

## 📝 Variables You'll Need

### Hook Variables
```python
{
    "question": "intriguing question",
    "claim": "bold statement",
    "percentage": "statistic",
    "false_belief": "misconception",
    "reality": "true fact"
}
```

### Body Variables
```python
{
    "problem_statement": "the issue",
    "who_affected": "audience",
    "mechanism": "how it works",
    "scenario": "concrete example",
    "key_observation": "what to notice",
    "lesson": "takeaway"
}
```

### CTA Variables
```python
{
    "key_takeaway": "main lesson",
    "action_verb": "subscribe/comment/share",
    "topic": "subject area",
    "teaser": "next video hint"
}
```

---

## ✅ Quality Checklist

### Before Publishing
- [ ] Hook grabs attention in 5s
- [ ] Body clearly explains problem + solution
- [ ] Example is concrete and relatable
- [ ] Keywords are 3-7 per segment
- [ ] CTA matches your channel goals
- [ ] Total duration matches target
- [ ] Tone is consistent throughout
- [ ] No jargon unless explained

---

## 🔗 Integration Example

```python
# In your video generator
from script_template_manager import ScriptTemplateManager

class VideoGenerator:
    def __init__(self):
        self.templates = ScriptTemplateManager()
    
    def create_video(self, channel, topic, variables):
        # Build script
        script = self.templates.build_script(channel, topic, variables)
        
        # Extract emphasis
        emphasis = self.templates.generate_emphasis_plan(
            script["body"]["example"]["full"]
        )
        
        # Generate audio
        audio_file = self.tts.generate(
            script["hook"]["example"]["full"],
            script["body"]["example"]["full"],
            script["cta"]["example"]["full"]
        )
        
        # Assemble video
        video = self.assembler.create(audio_file, emphasis)
        
        return video
```

---

## 📚 File Reference

| File | What | Why | When |
|------|------|-----|------|
| `hooks.json` | 5 hook templates | Choose opening | Always first |
| `body_segments.json` | 3 body patterns | Choose main content | After hook |
| `cta_endings.json` | 5 CTA options | Choose close | Always last |
| `emphasis_keywords.json` | Keyword system | Emphasis planning | During editing |
| `config.json` | Master config | Settings | Setup or customize |
| `script_template_manager.py` | Python class | Programmatic use | In code |
| `integration_examples.py` | 9 code examples | Learn patterns | Learning |
| `README.md` | Full guide | Complete learning | Deep dive |
| `QUICK_REFERENCE.md` | Quick lookup | Quick answers | During dev |
| `SUMMARY.md` | Overview | Feature summary | Understanding |
| `INDEX.md` | Navigation | Find files | Reference |

---

## 🎬 Example: Complete Script

**Channel**: Quiet Alpha | **Topic**: Betting Systems | **Duration**: ~50s

```
HOOK (5s):
"I'm going to tell you something most people never understand. 
The house doesn't cheat—it's mathematically designed to win. 
Stay with me."

BODY (30s):
"Most people think betting is about luck. But actually, 
it's mathematical structure. Here's what happens: they set odds 
based on betting volume. For example, with 1000 bets split 50/50, 
the house keeps a cut from both sides. Notice how regardless of 
outcome, they profit. This shows it's not about who's right—
it's about the system."

CTA (15s):
"So here's what we learned: systems are designed to concentrate wealth. 
Subscribe to see more. I break down how systems win every week. 
Next: How central banks designed their own version. 
You won't want to miss it."

TOTAL: 50 seconds | ~265 words | Ready for TTS and video
```

---

## 🚀 Next Step

Choose your path above and get started! 

**Don't know where to start?**
→ Read QUICK_REFERENCE.md (5 minutes)

**Want to build something now?**
→ Run: `python integration_examples.py`

**Need the full picture?**
→ Read: README.md (15 minutes)

---

**Location**: `/tmp/vidgen/templates/script_formats/`
**Created**: January 19, 2025
**Status**: ✅ Ready to Use
