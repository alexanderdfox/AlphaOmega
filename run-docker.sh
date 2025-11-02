#!/bin/bash

echo "🐳 Superbook MMO - Docker Quick Start"
echo "======================================"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    echo ""
    read -p "Enter your OpenAI API key: " api_key
    read -p "Enter a secret key (or press Enter for default): " secret_key
    
    echo "OPENAI_API_KEY=$api_key" > .env
    if [ -n "$secret_key" ]; then
        echo "SECRET_KEY=$secret_key" >> .env
    else
        echo "SECRET_KEY=superbook-mmo-secret-key-change-in-production" >> .env
    fi
    echo ""
    echo "✅ .env file created"
    echo ""
fi

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker first."
    exit 1
fi

echo "✅ Docker found: $(docker --version)"
echo ""

# Ask for mode
echo "Choose mode:"
echo "1) Development (hot reload)"
echo "2) Production"
read -p "Enter choice [1]: " mode
mode=${mode:-1}

echo ""
echo "🚀 Starting Superbook MMO..."
echo ""

if [ "$mode" == "1" ]; then
    echo "📝 Development mode selected"
    docker-compose -f docker-compose.dev.yml up --build
else
    echo "🏭 Production mode selected"
    docker-compose up -d --build
    echo ""
    echo "✅ Server started in background"
    echo "📊 View logs: docker-compose logs -f"
    echo "🛑 Stop server: docker-compose down"
    echo "🌐 Access at: http://localhost:8000"
fi

