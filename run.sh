#!/bin/bash

echo "🚀 Starting Superbook MMO..."
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    echo "Creating from template..."
    cp .env.example .env
    echo ""
    echo "⚠️  Please edit .env and add your OpenAI API key"
    echo "Press Enter when done..."
    read
fi

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Check if dependencies are installed
if ! python3 -c "import flask" &> /dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Create data directory
mkdir -p data

# Run the app
echo ""
echo "✨ Starting server on http://localhost:5000"
echo "Press Ctrl+C to stop"
echo ""
python3 app.py

