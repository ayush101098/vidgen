# 🎬 SCRIPT TEMPLATES - QUICK REFERENCE

## 📁 Files Created

| File | Purpose | Contains |
|------|---------|----------|
| `hooks.json` | Hook templates | 5 hook types with examples |
| `body_segments.json` | Body content | 3 segment patterns |
| `cta_endings.json` | Call-to-action | 5 different CTAs |
| `emphasis_keywords.json` | Keyword extraction | Categories + techniques |
| `config.json` | Master config | Channels + settings |
| `script_template_manager.py` | Python utility | Template loading & building |
| `README.md` | Full documentation | Complete guide |
| `QUICK_REFERENCE.md` | This file | Quick lookup |

## 🎯 Template Types at a Glance

### HOOKS (First 5 seconds)

| Type | Pattern | Best For | Example |
|------|---------|----------|---------|
| **Question** | question → reveal → transition | Curiosity | "Did you know?" |
| **Stat** | statistic → context → hook | Data-driven | "97% fail..." |
| **Story** | character → conflict → revelation | Narrative | "John lost it all..." |
| **Bold Claim** | claim → evidence → transition | Contrarian | "By design, not accident" |
| **Contradiction** | belief → reality → impact | Debunking | "You've been told X, actually..." |

### BODY SEGMENTS (Main content, 25-50s)

| Type | Structure | Duration | Words |
|------|-----------|----------|-------|
| **Problem→Explanation→Example** | 8s + 12s + 10s | 30s | ~150 |
| **Comparison/Contrast** | 7s + 8s + 10s | 25s | ~125 |
| **Build-Up (Layered)** | 4 layers × 5s | 20s | ~100 |

### CTA ENDINGS (Last 10-15 seconds)

| Type | Goal | Tone | Example |
|------|------|------|---------|
| **Subscribe** | Build audience | Educational | "Subscribe for more" |
| **Question** | Community | Engaging | "Comment your thoughts" |
| **Action** | Direct behavior | Empowering | "Start today" |
| **Controversy** | Community of believers | Bold | "Comment if you see it" |
| **Soft Reminder** | Gentle engagement | Friendly | "Thanks for watching" |

## 🔧 Quick Commands

### Load Manager
```python
from script_template_manager import ScriptTemplateManager
m = ScriptTemplateManager()
```

### See All Options
```python
m.get_available_options()
```

### Get Hook
```python
m.get_hook_template("bold_claim_hook")
m.get_hook_template("question_hook")
m.get_hook_template("story_hook")
```

### Get Body
```python
m.get_body_template("problem_explanation_example")
m.get_body_template("comparison_contrast")
m.get_body_template("build_up")
```

### Get CTA
```python
m.get_cta_template("subscribe_cta")
m.get_cta_template("action_cta")
m.get_cta_template("controversy_cta")
```

### Build Complete Script
```python
script = m.build_script(
    channel="quiet_alpha",
    topic="Your topic",
    variables={
        "hook": {...},
        "body": {...},
        "cta": {...}
    }
)
```

### Extract Keywords
```python
m.extract_emphasis_keywords(script_text)
m.generate_emphasis_plan(script_text)
```

## 📊 Channel Defaults

### Quiet Alpha (Financial Education)
- **Hook**: bold_claim_hook
- **Body**: problem_explanation_example
- **CTA**: subscribe_cta
- **Tone**: analytical, calm, authoritative
- **Duration**: 600s
- **Words**: 400

### Story Driven
- **Hook**: story_hook
- **Body**: comparison_contrast
- **CTA**: action_cta
- **Tone**: personal, engaging, relatable
- **Duration**: 450s
- **Words**: 350

### Controversy
- **Hook**: contradiction_hook
- **Body**: build_up
- **CTA**: controversy_cta
- **Tone**: questioning, investigative, bold
- **Duration**: 540s
- **Words**: 380

## ⚡ Emphasis Techniques

```
PAUSE (1s)           → Let statement sink in
REPETITION (2x)      → Reinforce concept
CONTRAST             → False vs. True
VOLUME CHANGE        → Highlight important
SILENCE (0.5s)       → Before reveal
```

## 🎨 Emphasis Profiles

```
HIGH_STAKES          → High pause, high keyword density
EMOTIONAL_NARRATIVE  → High volume changes
HIGH_TENSION_REVEAL  → Very high pause frequency
SOFT_ENGAGING        → Low everything, casual tone
```

## 📝 Common Variables

### Hook Variables
```
"question": "intriguing opening"
"claim": "bold statement"
"percentage": "stat number"
"false_belief": "misconception"
"reality": "actual truth"
```

### Body Variables
```
"problem_statement": "the issue"
"mechanism": "how it works"
"scenario": "concrete example"
"key_observation": "what to notice"
"lesson": "takeaway"
```

### CTA Variables
```
"key_takeaway": "main lesson"
"action_verb": "subscribe/comment/share"
"teaser": "next video hint"
```

## ✅ Quality Checklist

### Hook Quality
- [ ] Grabs attention in 5s
- [ ] Creates curiosity gap
- [ ] Leads naturally to body
- [ ] Matches tone

### Body Quality
- [ ] Clear problem + explanation
- [ ] Includes data/example
- [ ] Within duration target
- [ ] Logical flow

### CTA Quality
- [ ] Clear call-to-action
- [ ] Reinforces message
- [ ] Appropriate urgency
- [ ] Matches channel

### Keywords Quality
- [ ] 3-7 per segment
- [ ] Evenly spaced
- [ ] With emphasis technique
- [ ] Aligned with tone

## 🚀 Workflow

1. **Choose Channel** → Get default templates
2. **Customize** → Fill in variables for your topic
3. **Build Script** → Use `build_script()` method
4. **Extract Keywords** → Use `extract_emphasis_keywords()`
5. **Generate Plan** → Use `generate_emphasis_plan()`
6. **Apply Emphasis** → Follow recommended techniques
7. **Quality Check** → Validate against checklist

## 📍 File Locations

```
/tmp/vidgen/templates/script_formats/
├── hooks.json
├── body_segments.json
├── cta_endings.json
├── emphasis_keywords.json
├── config.json
├── script_template_manager.py
├── README.md
└── QUICK_REFERENCE.md (this file)
```

## 🎬 Example: 30-Second Complete Script

**Channel**: Quiet Alpha
**Topic**: Betting Systems

**Hook (5s)**
"I'm going to tell you something most people never understand. Betting companies profit through structure, not luck. Stay with me."

**Body (18s)**
"Here's how: they take a cut from every bet. With 1,000 bets split 50/50, they win regardless of outcome. The system is designed that way."

**CTA (7s)**
"If this changed your perspective, subscribe for more breakdowns. Next: Why banks control everything. Don't miss it."

**Total: 30s, ~150 words, ~3 emphasis points**

## 💡 Pro Tips

1. **Customize for Your Audience** → Adjust tone and examples
2. **Mix and Match** → Use any hook + body + CTA combo
3. **Test Emphasis** → Different keywords for different topics
4. **Create New Channels** → Add custom channel configs
5. **Build Library** → Save working combinations

## 🔗 Integration Points

```python
# In your video generator
from script_template_manager import ScriptTemplateManager

generator = VideoGenerator()
manager = ScriptTemplateManager()

# Build script using templates
script = manager.build_script(...)

# Add to your pipeline
generator.generate_voice(script)
generator.generate_visuals(script)
generator.assemble_video(script)
```

---

**Location**: `/tmp/vidgen/templates/script_formats/`
**Version**: 1.0
**Updated**: January 19, 2025
