#!/bin/bash

# ClauseGuard AI — One-Command Startup Script
# Usage: chmod +x run.sh && ./run.sh

set -e

echo "╔══════════════════════════════════════════════╗"
echo "║       ClauseGuard AI — Contract Analyzer      ║"
echo "╚══════════════════════════════════════════════╝"
echo ""

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not found. Please install Python 3.9+."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo "✅ Python $PYTHON_VERSION detected"

# Navigate to project directory
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
pip install -r backend/requirements.txt --quiet

# Create uploads directory
mkdir -p backend/uploads

# Check for API key
if [ -z "$OPENAI_API_KEY" ]; then
    echo ""
    echo "⚠️  OPENAI_API_KEY is not set."
    echo "   The app will work in Demo Mode."
    echo "   You can also set your API key in the app's Settings panel."
    echo ""
else
    echo "✅ OpenAI API key detected"
fi

# Start the server
echo ""
echo "🚀 Starting ClauseGuard AI..."
echo "   Server: http://localhost:8000"
echo "   Press Ctrl+C to stop"
echo ""

cd backend
python3 main.py
