#!/usr/bin/env python3
"""
QUICK START: Generate Your Video

This is the simplest way to generate the complete video from your script.

Required:
  - Ollama installed and running
  - Python dependencies installed
  - ~45-60 minutes wait time (depending on system)
"""

import sys
import os

def print_header():
    print("\n" + "=" * 80)
    print("🎬 VIDEO GENERATION - QUICK START".center(80))
    print("Why Most Money Systems Fail (Even When They Work at First)".center(80))
    print("=" * 80)

def check_dependencies():
    """Check if required dependencies are available"""
    print("\n✓ Checking dependencies...\n")
    
    checks = {
        "python": "python3 --version",
        "ffmpeg": "ffmpeg -version 2>&1 | head -1",
    }
    
    missing = []
    for dep, cmd in checks.items():
        try:
            result = os.popen(cmd).read()
            if result:
                print(f"  ✓ {dep.upper():15} {result.split(chr(10))[0][:50]}")
            else:
                missing.append(dep)
        except:
            missing.append(dep)
    
    # Check Python imports
    required_modules = [
        'pydantic', 'requests', 'pyyaml', 'python-dotenv', 'numpy', 'scipy'
    ]
    
    print("\n✓ Checking Python modules...")
    for module in required_modules:
        import_name = module.replace('-', '_')
        try:
            __import__(import_name)
            print(f"  ✓ {module}")
        except ImportError:
            print(f"  ✗ {module} - MISSING")
            missing.append(module)
    
    if missing:
        print(f"\n⚠️  Missing dependencies: {', '.join(missing)}")
        print("\nTo install:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\n✓ All dependencies found!")
    return True

def check_ollama():
    """Check if Ollama is running"""
    print("\n✓ Checking Ollama...")
    
    # Check if ollama command exists
    result = os.popen("which ollama 2>/dev/null").read()
    if not result:
        print("  ✗ Ollama not found in PATH")
        print("\n  To install Ollama:")
        print("    macOS: Download from https://ollama.ai/download/mac")
        print("    Linux: curl -fsSL https://ollama.ai/install.sh | sh")
        print("    Windows: Download from https://ollama.ai/download/windows")
        print("\n  Then pull a model:")
        print("    ollama pull llama3.1:8b")
        return False
    
    print("  ✓ Ollama found")
    
    # Check if Ollama service is running
    result = os.popen("curl -s http://localhost:11434/api/tags 2>/dev/null").read()
    if "error" not in result.lower() and result:
        print("  ✓ Ollama service running at localhost:11434")
        return True
    else:
        print("  ✗ Ollama service not running")
        print("\n  Start Ollama in another terminal:")
        print("    ollama serve")
        return False

def print_instructions():
    """Print setup and running instructions"""
    print("\n" + "=" * 80)
    print("📝 SETUP INSTRUCTIONS".center(80))
    print("=" * 80)
    
    print("""
1️⃣  INSTALL OLLAMA (if not already installed):
   
   macOS:
   • Download from: https://ollama.ai/download/mac
   • Or visit: https://ollama.ai for instructions
   
   Linux:
   curl -fsSL https://ollama.ai/install.sh | sh
   
   Windows:
   Download from: https://ollama.ai/download/windows

2️⃣  PULL AN OLLAMA MODEL (one time only):
   
   ollama pull llama3.1:8b
   
   Or try the smaller/faster version:
   ollama pull mistral

3️⃣  INSTALL PYTHON DEPENDENCIES:
   
   pip install -r requirements.txt

4️⃣  RUN VIDEO GENERATION:
   
   Terminal 1 - Start Ollama:
   $ ollama serve
   
   Terminal 2 - Generate video:
   $ cd /tmp/vidgen
   $ python generate_money_systems_video.py
""")

def print_generation_info():
    """Print information about what will be generated"""
    print("\n" + "=" * 80)
    print("📊 WHAT GETS GENERATED".center(80))
    print("=" * 80)
    
    print("""
VIDEO OUTPUT:
  📁 output/TIMESTAMP/
     ├── output_video.mp4 ..................... 🎬 FINAL VIDEO FILE
     ├── script.json .......................... Script segments & timing
     ├── project.json ......................... Full project config
     ├── voice/
     │   ├── segment_001.mp3 ................. Intro narration
     │   ├── segment_002.mp3 ................. Setup narration
     │   └── ... (10 segments total)
     └── visuals/
         ├── bg_clips/ ........................ Stock footage
         ├── overlays/ ........................ Text & graphics
         └── transitions/ ..................... Effects

VIDEO SPECS:
  • Format: MP4 (H.264 + AAC)
  • Resolution: 1920x1080 (Full HD)
  • Frame Rate: 30 fps
  • Duration: ~10:45
  • File Size: ~500-800 MB
  • Sections: 10 key segments with proper timing

CONTENT INCLUDED:
  ✓ Pattern break hook
  ✓ 8 main sections with key concepts
  ✓ Reframed closing message
  ✓ Call to action exit hook
  ✓ Stock footage visuals
  ✓ Text overlays on emphasis points
  ✓ Professional pacing and timing
""")

def print_timing_estimate():
    """Print time estimate for generation"""
    print("\n" + "=" * 80)
    print("⏱️  TIME ESTIMATE".center(80))
    print("=" * 80)
    
    print("""
Typical generation timeline (total: 45-60 minutes):

  Step 1: Script Generation .......... 2-5 min   (LLM processing)
  Step 2: Voice Generation .......... 5-15 min   (TTS for each segment)
  Step 3: Visual Generation ........ 10-30 min   (Stock + AI images)
  Step 4: Video Assembly ............ 5-10 min   (FFmpeg composition)
  ────────────────────────────────────────
  TOTAL .............................. 45-60 min

Factors affecting speed:
  • System CPU/GPU speed
  • Ollama model size (smaller = faster)
  • Internet speed (for stock footage)
  • System memory (more = faster)

💡 TIP: First run will download models and assets. Subsequent runs are faster.
""")

def print_next_steps():
    """Print what to do after generation"""
    print("\n" + "=" * 80)
    print("✅ AFTER GENERATION".center(80))
    print("=" * 80)
    
    print("""
1. REVIEW THE VIDEO:
   • Open: output/TIMESTAMP/output_video.mp4
   • Check timing, audio levels, visuals

2. (OPTIONAL) EDIT:
   • Use Adobe Premiere, Final Cut Pro, or free software like DaVinci Resolve
   • Add chapters, enhance audio, color grade

3. UPLOAD TO YOUTUBE:
   • Add title, description, tags
   • Set thumbnail
   • Create playlist for Quiet Alpha channel

4. PROMOTE:
   • Share on your platforms
   • Add to "Money Systems" playlist
   • Link in community/description

SAMPLE YOUTUBE DESCRIPTION:
───────────────────────────────────────
Why Most Money Systems Fail (Even When They Work at First)

Systems don't fail randomly — they fail structurally.

In this video, I break down:
• Why early success is a trap
• The one variable most people ignore
• The rule every profitable system quietly follows

Key concepts:
✓ Early success hides reality
✓ Scale exposes weaknesses
✓ Risk of Ruin
✓ Asking the right questions
✓ Downside control over upside chase

Chapters:
0:00 - Pattern Break
0:07 - The Illusion
1:00 - Early Success Trap
3:00 - Scale is the Killer
5:00 - Risk of Ruin
6:45 - Wrong Questions
8:30 - The One Rule
10:30 - Subscribe

#Money #Systems #Risk #Finance
───────────────────────────────────────
""")

def main():
    print_header()
    
    deps_ok = check_dependencies()
    if not deps_ok:
        print("\n⚠️  Install missing dependencies first:")
        print("   pip install -r requirements.txt\n")
        return
    
    ollama_ok = check_ollama()
    if not ollama_ok:
        print("\n⚠️  Ollama setup required. See instructions below.\n")
    
    print_instructions()
    print_timing_estimate()
    print_generation_info()
    print_next_steps()
    
    print("\n" + "=" * 80)
    print("Ready to generate your video! 🚀".center(80))
    print("=" * 80 + "\n")

if __name__ == "__main__":
    main()
