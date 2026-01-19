#!/bin/bash

# Install Ollama and setup for Video Generation System
# Run: bash setup_ollama.sh

set -e

echo "================================"
echo "Ollama Setup for Video Generation"
echo "================================"
echo ""

# Check if Ollama is already installed
if command -v ollama &> /dev/null; then
    echo "✓ Ollama is already installed"
    ollama --version
else
    echo "Installing Ollama..."
    
    # Detect OS
    OS=$(uname -s)
    
    if [ "$OS" = "Darwin" ]; then
        echo "macOS detected"
        echo "Downloading Ollama for macOS..."
        curl -fsSL https://ollama.ai/install.sh | sh
    elif [ "$OS" = "Linux" ]; then
        echo "Linux detected"
        echo "Downloading Ollama for Linux..."
        curl -fsSL https://ollama.ai/install.sh | sh
    elif [ "$OS" = "MINGW64_NT" ] || [ "$OS" = "MSYS_NT" ]; then
        echo "Windows detected"
        echo "Downloading Ollama for Windows..."
        echo "Please visit https://ollama.ai/download/windows and run the installer"
        exit 1
    else
        echo "Unsupported OS: $OS"
        exit 1
    fi
fi

echo ""
echo "================================"
echo "Pulling Models"
echo "================================"
echo ""

# Pull models
MODELS=("llama3.1:8b" "mistral" "phi-3")

for model in "${MODELS[@]}"; do
    echo "Pulling $model..."
    ollama pull "$model" || echo "⚠️  Could not pull $model"
done

echo ""
echo "================================"
echo "Setup Complete"
echo "================================"
echo ""
echo "Next steps:"
echo "1. Start Ollama server:"
echo "   ollama serve"
echo ""
echo "2. In another terminal, start the API server:"
echo "   cd /path/to/vidgen"
echo "   python -m src.api.server"
echo ""
echo "3. Test the API:"
echo "   python src/api/client.py"
echo ""
