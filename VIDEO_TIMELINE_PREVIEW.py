#!/usr/bin/env python3
"""
VISUAL PREVIEW: Video Generation Timeline

Shows a visual timeline of your complete video with all segments, timing,
key concepts, and visual descriptions.
"""

def create_timeline():
    """Create visual video timeline"""
    
    timeline = [
        {
            "section": "INTRO: PATTERN BREAK HOOK",
            "timecode": "0:00 - 0:07",
            "duration": "7s",
            "key_phrase": "Most money systems... fail because they work — at first",
            "visual_concept": "Title card with abstract pattern breaking",
            "emphasis": "DANGER"
        },
        {
            "section": "SETUP: THE ILLUSION OF EARLY SUCCESS",
            "timecode": "0:07 - 0:35",
            "duration": "28s",
            "key_phrase": "Every year, millions find a system that 'works'... Then it collapses",
            "visual_concept": "Success stories → Scaling up → Catastrophic collapse",
            "emphasis": "PATTERN"
        },
        {
            "section": "CORE CLAIM: THREE POINTS",
            "timecode": "0:35 - 1:00",
            "duration": "25s",
            "key_phrase": "Systems don't fail randomly. They fail structurally.",
            "visual_concept": "Thesis statement with three key pillars",
            "emphasis": "STRUCTURE"
        },
        {
            "section": "SECTION 1: EARLY SUCCESS TRAP",
            "timecode": "1:00 - 3:00",
            "duration": "2:00",
            "key_phrase": "Variance hides reality. Early wins create confidence.",
            "visual_concept": "Coin flip math → Probability curves → Confidence cycle visualization",
            "emphasis": "VARIANCE"
        },
        {
            "section": "SECTION 2: SCALE BREAKS SYSTEMS",
            "timecode": "3:00 - 5:00",
            "duration": "2:00",
            "key_phrase": "Scale exposes: liquidity limits, slippage, clustering, tail events",
            "visual_concept": "Scaling progression with breaking points marked",
            "emphasis": "SCALE"
        },
        {
            "section": "SECTION 3: RISK OF RUIN",
            "timecode": "5:00 - 6:45",
            "duration": "1:45",
            "key_phrase": "Professionals track survival. You can be profitable with 90% ruin chance.",
            "visual_concept": "Risk formula → Probability distribution → Survival vs. Profit analysis",
            "emphasis": "SURVIVAL"
        },
        {
            "section": "SECTION 4: WRONG QUESTIONS",
            "timecode": "6:45 - 8:30",
            "duration": "1:45",
            "key_phrase": "People ask: 'How much?' They don't ask: 'What breaks this?'",
            "visual_concept": "Wrong questions vs. Right questions comparison",
            "emphasis": "QUESTIONS"
        },
        {
            "section": "SECTION 5: THE ONE RULE",
            "timecode": "8:30 - 9:45",
            "duration": "1:15",
            "key_phrase": "Control downside MORE aggressively than chase upside.",
            "visual_concept": "Downside control visualization with industry examples",
            "emphasis": "RULE"
        },
        {
            "section": "CLOSING: REFRAME THE GAME",
            "timecode": "9:45 - 10:30",
            "duration": "0:45",
            "key_phrase": "Goal: Find a system that doesn't kill you.",
            "visual_concept": "Mindset shift graphic with key questions",
            "emphasis": "MINDSET"
        },
        {
            "section": "EXIT HOOK: CALL TO ACTION",
            "timecode": "10:30 - 10:45",
            "duration": "0:15",
            "key_phrase": "Subscribe if you care about how money actually works.",
            "visual_concept": "Subscribe animation with next video teaser",
            "emphasis": "ACTION"
        },
    ]
    
    return timeline

def print_visual_timeline():
    """Print ASCII timeline visualization"""
    
    print("\n" + "=" * 100)
    print("VIDEO TIMELINE - VISUAL PREVIEW".center(100))
    print("Why Most Money Systems Fail (Even When They Work at First)".center(100))
    print("=" * 100 + "\n")
    
    timeline = create_timeline()
    
    # Print timeline
    print("COMPLETE VIDEO TIMELINE (10:45 total)\n")
    print("TIME    │ SECTION                              │ DURATION │ EMPHASIS")
    print("────────┼──────────────────────────────────────┼──────────┼─────────────────")
    
    for i, segment in enumerate(timeline, 1):
        time_code = segment['timecode'].ljust(5)
        section = segment['section'][:36].ljust(36)
        duration = segment['duration'].rjust(6)
        emphasis = segment['emphasis']
        print(f"{time_code} │ {section} │ {duration}  │ {emphasis}")
    
    print("\n")
    
    # Print detailed breakdown
    print("=" * 100)
    print("DETAILED SEGMENT BREAKDOWN".center(100))
    print("=" * 100 + "\n")
    
    for i, segment in enumerate(timeline, 1):
        bar_fill = "█" * int(int(segment['duration'].split(':')[0]) * 2 if ':' in segment['duration'] else int(segment['duration'].rstrip('s')))
        
        print(f"\n📍 SEGMENT {i:2d}: {segment['section']}")
        print(f"   ├─ Time: {segment['timecode']} ({segment['duration']})")
        print(f"   ├─ Key Phrase: \"{segment['key_phrase']}\"")
        print(f"   ├─ Visual: {segment['visual_concept']}")
        print(f"   └─ Focus: {segment['emphasis']}")
        print(f"   {bar_fill}  (Visual duration indicator)")
    
    print("\n")
    
    # Print visual breakdown by type
    print("=" * 100)
    print("VIDEO STRUCTURE BREAKDOWN".center(100))
    print("=" * 100 + "\n")
    
    intro_duration = 7 + 28 + 25  # Intro + Setup + Core Claim
    main_content = 120 + 120 + 105 + 105 + 75  # 4 main sections + section 5
    closing_duration = 45 + 15  # Closing + exit
    
    total_seconds = 645
    
    print(f"\n📊 VIDEO STRUCTURE BREAKDOWN:\n")
    print(f"  Introduction & Setup Phase")
    print(f"    • 0:00 - 1:00 (60s) ................ Hook + Thesis Statement")
    print(f"      └─ Attention grab + Problem framing")
    print(f"\n  Main Content Phase (Core Teaching)")
    print(f"    • 1:00 - 9:45 (525s = 8:45) ....... Five Main Sections + Concepts")
    print(f"      ├─ 1:00-3:00: Early Success Trap (120s)")
    print(f"      ├─ 3:00-5:00: Scale Kills Systems (120s)")
    print(f"      ├─ 5:00-6:45: Risk of Ruin (105s)")
    print(f"      ├─ 6:45-8:30: Wrong Questions (105s)")
    print(f"      └─ 8:30-9:45: The One Rule (75s)")
    print(f"\n  Closing & Action Phase")
    print(f"    • 9:45 - 10:45 (60s) .............. Closing + CTA")
    print(f"      ├─ 9:45-10:30: Reframe (45s)")
    print(f"      └─ 10:30-10:45: Exit Hook (15s)")
    
    print(f"\n  TOTAL DURATION: 10:45 (645 seconds)\n")
    
    # Print visual distribution
    print(f"📈 TIME DISTRIBUTION:\n")
    print(f"  Hook & Thesis ........... {60:3d}s ({60/total_seconds*100:5.1f}%) ████░░░░░░░░░░░░░░░░")
    print(f"  Main Content ............ {525:3d}s ({525/total_seconds*100:5.1f}%) ████████████████████████████████")
    print(f"  Closing & CTA ........... {60:3d}s ({60/total_seconds*100:5.1f}%) ████░░░░░░░░░░░░░░░░")
    
    print(f"\n")
    
    # Print key concepts
    print("=" * 100)
    print("KEY CONCEPTS COVERED".center(100))
    print("=" * 100 + "\n")
    
    concepts = [
        ("Early success is deceptive", "1:00-3:00", "Shows how variance hides negative expected value"),
        ("Scale is the killer", "3:00-5:00", "Reveals how systems break under real-world conditions"),
        ("Risk of Ruin concept", "5:00-6:45", "Explains survival probability vs. profit metrics"),
        ("Wrong questions", "6:45-8:30", "Identifies what experts ask that amateurs don't"),
        ("The One Rule", "8:30-9:45", "Downside control > Upside chase (universal principle)"),
    ]
    
    for i, (concept, time, detail) in enumerate(concepts, 1):
        print(f"  {i}. {concept:30s} [{time}]")
        print(f"     └─ {detail}\n")
    
    # Print visual techniques
    print("=" * 100)
    print("VISUAL TECHNIQUES & ASSETS".center(100))
    print("=" * 100 + "\n")
    
    visual_assets = {
        "Animations": [
            "Pattern breaking (intro)",
            "Success → Collapse sequence",
            "Coin flip simulation",
            "Probability curves",
            "Scale progression",
            "Risk probability distribution",
            "Mindset shift graphic",
            "Subscribe animation"
        ],
        "Stock Footage": [
            "Trading/financial markets",
            "Success metrics/celebrations",
            "Business scaling footage",
            "Economic/market footage",
            "Professional environments"
        ],
        "Graphics/Overlays": [
            "Formula visualizations",
            "Comparison charts",
            "Key phrases highlighted",
            "Timeline graphics",
            "Emphasis text overlays",
            "Chapter markers",
            "Next video teaser"
        ],
        "Transitions": [
            "Fade between sections",
            "Zoom on key concepts",
            "Slide transitions",
            "Dissolve effects"
        ]
    }
    
    for category, items in visual_assets.items():
        print(f"  {category}:")
        for item in items:
            print(f"    ✓ {item}")
        print()
    
    print("=" * 100)
    print("GENERATION STATUS: READY TO CREATE 🎬".center(100))
    print("=" * 100 + "\n")

def main():
    print_visual_timeline()
    
    print("\n📝 NEXT STEP:\n")
    print("   To generate your video, run:")
    print("   $ python generate_money_systems_video.py\n")
    print("   Ensure Ollama is running:")
    print("   $ ollama serve\n")

if __name__ == "__main__":
    main()
