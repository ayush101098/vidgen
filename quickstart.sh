#!/bin/bash

# Quick start script for Video Generation System

set -e

echo "================================"
echo "Video Generation System - Quick Start"
echo "================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 not found. Please install Python 3.9+"
    exit 1
fi

echo "✓ Python $(python3 --version | awk '{print $2}')"

# Check dependencies
echo ""
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Check Ollama
echo ""
echo "Checking Ollama..."
if command -v ollama &> /dev/null; then
    echo "✓ Ollama installed: $(ollama --version)"
else
    echo "⚠️  Ollama not installed"
    echo "Run: bash setup_ollama.sh"
fi

# Check FFmpeg
echo ""
echo "Checking FFmpeg..."
if command -v ffmpeg &> /dev/null; then
    echo "✓ FFmpeg available"
else
    echo "⚠️  FFmpeg not found"
    echo "Install with: brew install ffmpeg  (macOS)"
    echo "            apt install ffmpeg     (Linux)"
fi

echo ""
echo "================================"
echo "Quick Start Options"
echo "================================"
echo ""
echo "Option 1: Run API Server"
echo "  python -m src.api.server"
echo ""
echo "Option 2: Run CLI"
echo "  python main.py --topic 'Your Topic'"
echo ""
echo "Option 3: Run in Docker"
echo "  docker-compose up"
echo ""
