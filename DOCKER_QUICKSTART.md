# Docker Quick Start Guide 🐳

Get Superbook MMO running in 60 seconds with Docker!

## Prerequisites

- Docker installed ([Get Docker](https://docs.docker.com/get-docker/))
- OpenAI API key ([Get Key](https://platform.openai.com/api-keys))

## 🚀 Fastest Method

### Using the Quick Start Script

```bash
./run-docker.sh
```

The script will:
1. Check for Docker
2. Create `.env` file if needed
3. Start the server
4. Show you the URL

**That's it!** 🎉

## 📋 Manual Setup

### Step 1: Create Environment File

```bash
cat > .env << EOF
OPENAI_API_KEY=your_key_here
SECRET_KEY=your_secret_here
EOF
```

### Step 2: Start with Docker Compose

```bash
# Production (background)
docker-compose up -d

# Development (foreground with hot reload)
docker-compose -f docker-compose.dev.yml up
```

### Step 3: Access the Game

Open your browser:
```
http://localhost:8000
```

## 🛠️ Common Commands

```bash
# View logs
docker-compose logs -f

# Stop server
docker-compose down

# Restart server
docker-compose restart

# Rebuild (after code changes)
docker-compose up -d --build

# Check status
docker-compose ps
```

## 🐛 Troubleshooting

### "Port 5000 already in use"

Edit `docker-compose.yml`:
```yaml
ports:
  - "8080:5000"  # Change to any free port
```

### "Cannot connect to server"

Check if container is running:
```bash
docker ps
docker-compose logs
```

### "Database error"

Reset data:
```bash
docker-compose down
rm -rf data/
docker-compose up -d
```

## 📚 More Information

- Full Docker guide: [DOCKER_SETUP.md](DOCKER_SETUP.md)
- General setup: [MMO_SETUP.md](MMO_SETUP.md)
- Features: [MMO_FEATURES.md](MMO_FEATURES.md)

---

**Enjoy your containerized Superbook MMO!** ⏰📜✨

