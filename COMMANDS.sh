#!/bin/bash
# QUICK REFERENCE: All Commands for Video Generation

# ═════════════════════════════════════════════════════════════════
# VIDEO GENERATION - QUICK REFERENCE COMMANDS
# ═════════════════════════════════════════════════════════════════

# SETUP (One-time, ~5 minutes)
# ═════════════════════════════════════════════════════════════════

# 1. Install Ollama
#    macOS: Download from https://ollama.ai/download/mac
#    Linux: curl -fsSL https://ollama.ai/install.sh | sh

# 2. Verify Ollama installation
ollama --version

# 3. Pull a model (choose one)
ollama pull llama3.1:8b        # Recommended (8GB, high quality)
# OR
ollama pull mistral            # Faster alternative (7GB)

# 4. Verify model installed
ollama list

# 5. Install Python dependencies
cd /tmp/vidgen
pip install -r requirements.txt


# GENERATE YOUR VIDEO (45-60 minutes)
# ═════════════════════════════════════════════════════════════════

# Terminal 1 (keep running in background)
ollama serve

# Terminal 2 (in another terminal)
cd /tmp/vidgen
python generate_money_systems_video.py


# HELPER COMMANDS
# ═════════════════════════════════════════════════════════════════

# Check setup & dependencies
python QUICK_START.py

# View video structure & segments
python generate_video_report.py

# See visual timeline
python VIDEO_TIMELINE_PREVIEW.py

# Read main documentation
cat INDEX.md

# Read setup guide
cat GENERATE_VIDEO_GUIDE.md

# Read video breakdown
cat VIDEO_GENERATION_SUMMARY.md

# View final deliverables
cat FINAL_DELIVERABLES.txt

# View this file
cat COMMANDS.sh


# AFTER GENERATION
# ═════════════════════════════════════════════════════════════════

# Find your video (check output folder)
ls -lah /tmp/vidgen/output/

# Play the video (macOS)
open /tmp/vidgen/output/*/output_video.mp4

# Play the video (Linux)
vlc /tmp/vidgen/output/*/output_video.mp4

# Check video file size
du -h /tmp/vidgen/output/*/output_video.mp4

# Get video info
ffmpeg -i /tmp/vidgen/output/*/output_video.mp4 -hide_banner


# PROJECT STRUCTURE
# ═════════════════════════════════════════════════════════════════

# View all generated files
ls -lah /tmp/vidgen/

# View main scripts
ls -lah /tmp/vidgen/*.py

# View documentation
ls -lah /tmp/vidgen/*.md

# View output structure
ls -R /tmp/vidgen/output/


# TROUBLESHOOTING
# ═════════════════════════════════════════════════════════════════

# Check if Ollama is running
curl -s http://localhost:11434/api/tags

# Check Python version
python --version

# Check FFmpeg
ffmpeg -version

# List available Python packages
pip list | grep -E "(pydantic|requests|ollama|TTS)"

# Check disk space
df -h /tmp/vidgen

# View generation logs (if any)
cat /tmp/vidgen/output/*/generation.log 2>/dev/null


# CLEANUP
# ═════════════════════════════════════════════════════════════════

# Remove old output folders (keep latest)
# rm -rf /tmp/vidgen/output/[OLD_TIMESTAMP]

# Remove Python cache
find /tmp/vidgen -name __pycache__ -type d -exec rm -r {} + 2>/dev/null

# Clean pip cache
pip cache purge


# USEFUL INFO
# ═════════════════════════════════════════════════════════════════

# Video specifications:
# Duration: 10:45 (645 seconds)
# Format: MP4 (H.264 + AAC)
# Resolution: 1920×1080
# Frame Rate: 30 fps
# File Size: ~500-800 MB

# Key files:
# - Script: quiet_alpha_script.md
# - Main generator: generate_money_systems_video.py
# - Documentation: INDEX.md (START HERE)
# - Output video: output/[TIMESTAMP]/output_video.mp4

# For questions:
# 1. Read: INDEX.md
# 2. Check: python QUICK_START.py
# 3. See: GENERATE_VIDEO_GUIDE.md

echo "═════════════════════════════════════════════════════════════════"
echo "✅ Video generation package is ready!"
echo "═════════════════════════════════════════════════════════════════"
echo ""
echo "Quick start:"
echo "  1. cat INDEX.md"
echo "  2. python QUICK_START.py"
echo "  3. python generate_money_systems_video.py"
echo ""
echo "═════════════════════════════════════════════════════════════════"
