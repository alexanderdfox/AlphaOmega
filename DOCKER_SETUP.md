# Docker Setup Guide - Superbook MMO

## Quick Start with Docker

### Prerequisites

- Docker installed ([Get Docker](https://docs.docker.com/get-docker/))
- Docker Compose installed (usually included with Docker Desktop)
- OpenAI API key

### Installation

1. **Clone or navigate to project directory**

2. **Create `.env` file**
   ```bash
   cat > .env << EOF
   OPENAI_API_KEY=your_openai_api_key_here
   SECRET_KEY=your_strong_random_secret_key
   EOF
   ```

3. **Build and run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

4. **Open in browser**
   ```
   http://localhost:8000
   ```

5. **View logs**
   ```bash
   docker-compose logs -f
   ```

6. **Stop the container**
   ```bash
   docker-compose down
   ```

## Docker Commands

### Build and Run

**Using Docker Compose (Recommended):**
```bash
# Build and start
docker-compose up -d

# Build without cache
docker-compose build --no-cache

# Start
docker-compose start

# Stop
docker-compose stop

# Stop and remove
docker-compose down

# View logs
docker-compose logs -f

# Restart
docker-compose restart
```

**Using Docker directly:**
```bash
# Build image
docker build -t superbook-mmo .

# Run container
docker run -d \
  --name superbook-mmo \
  -p 8000:5000 \
  -e OPENAI_API_KEY=your_key \
  -e SECRET_KEY=your_secret \
  -v $(pwd)/data:/app/data \
  superbook-mmo

# View logs
docker logs -f superbook-mmo

# Stop
docker stop superbook-mmo

# Remove
docker rm superbook-mmo
```

## Environment Variables

Create `.env` file in project root:

```env
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Recommended to change
SECRET_KEY=generate_strong_random_secret

# Optional
FLASK_ENV=production
```

**Generate strong secret key:**
```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

## Configuration Options

### Port Configuration

Default port is 8000. To change:
```yaml
ports:
  - "9000:5000"  # Change 9000 to your preferred host port
```

### Volume Mounts

Data is persisted in `./data/` directory.

To backup:
```bash
# Backup data
tar -czf backup-$(date +%Y%m%d).tar.gz data/

# Restore
tar -xzf backup-YYYYMMDD.tar.gz
```

### Resource Limits

Add to `docker-compose.yml`:
```yaml
services:
  superbook-mmo:
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
        reservations:
          cpus: '1'
          memory: 1G
```

## Production Deployment

### Docker Compose Production

Create `docker-compose.prod.yml`:
```yaml
version: '3.8'

services:
  superbook-mmo:
    extends:
      file: docker-compose.yml
      service: superbook-mmo
    environment:
      - FLASK_ENV=production
      - SECRET_KEY=${SECRET_KEY}
    restart: always
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

Run:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Reverse Proxy with Nginx

Create `nginx.conf`:
```nginx
server {
    listen 80;
    server_name superbook.example.com;

    location / {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Health Checks

The container includes automatic health checks:

```bash
# Check health
docker inspect --format='{{.State.Health.Status}}' superbook-mmo

# View health logs
docker inspect --format='{{json .State.Health}}' superbook-mmo | python3 -m json.tool
```

## Troubleshooting

### Container won't start

**Check logs:**
```bash
docker-compose logs superbook-mmo
```

**Common issues:**

1. **Port already in use**
   ```bash
   # Change port in docker-compose.yml
   ports:
     - "9000:5000"
   ```

2. **Database error**
   ```bash
   # Remove old data and restart
   rm -rf data/
   docker-compose down -v
   docker-compose up -d
   ```

3. **OpenAI API error**
   ```bash
   # Verify .env file
   cat .env | grep OPENAI_API_KEY
   ```

### Container keeps restarting

**Debug:**
```bash
# Check exit status
docker ps -a

# View last logs
docker logs superbook-mmo --tail 100

# Run interactively
docker-compose run --rm superbook-mmo python app.py
```

### Permission errors

**Fix permissions:**
```bash
# Fix data directory
chmod -R 777 data/

# Or recreate container
docker-compose down -v
docker-compose up -d
```

### Update application

**Rebuild:**
```bash
# Pull changes
git pull

# Rebuild and restart
docker-compose down
docker-compose up -d --build
```

## Docker Hub Deployment

### Build and Push

```bash
# Build
docker build -t yourusername/superbook-mmo:latest .

# Tag
docker tag superbook-mmo:latest yourusername/superbook-mmo:v1.0.0

# Push
docker push yourusername/superbook-mmo:latest
```

### Pull and Run

```bash
docker pull yourusername/superbook-mmo:latest
docker run -d -p 5000:5000 \
  -e OPENAI_API_KEY=$OPENAI_API_KEY \
  yourusername/superbook-mmo:latest
```

## Development with Docker

### Hot Reload

For development, mount code as volume:

```yaml
services:
  superbook-mmo:
    volumes:
      - ./data:/app/data
      - ./app.py:/app/app.py  # Mount app for hot reload
      - ./templates:/app/templates
      - ./static:/app/static
    environment:
      - FLASK_ENV=development
    command: python app.py
```

### Debug Mode

```bash
docker-compose exec superbook-mmo python -c "import pdb; pdb.set_trace()"
```

## Monitoring

### Container Stats

```bash
# Resource usage
docker stats superbook-mmo

# Detailed info
docker inspect superbook-mmo
```

### Logs Management

```bash
# Follow logs
docker-compose logs -f

# Last 100 lines
docker-compose logs --tail=100

# Logs since timestamp
docker-compose logs --since="2024-01-01T00:00:00"
```

## Backup and Restore

### Backup

```bash
# Backup data directory
tar -czf superbook-backup-$(date +%Y%m%d).tar.gz data/

# Backup entire setup
docker-compose exec superbook-mmo tar -czf /tmp/backup.tar.gz /app/data/
docker cp superbook-mmo:/tmp/backup.tar.gz ./backup.tar.gz
```

### Restore

```bash
# Stop container
docker-compose down

# Extract backup
tar -xzf backup.tar.gz

# Start container
docker-compose up -d
```

## Security Best Practices

1. **Use strong SECRET_KEY**
2. **Don't commit .env to git**
3. **Run as non-root user** (already configured)
4. **Keep images updated**
5. **Use HTTPS in production**
6. **Limit resources**
7. **Regular backups**

## Multi-container Setup

For scalable deployment:

```yaml
version: '3.8'

services:
  app:
    build: .
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379
  
  redis:
    image: redis:alpine
    volumes:
      - redis-data:/data
  
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf

volumes:
  redis-data:
```

## Next Steps

1. ✅ Docker setup complete
2. Configure your `.env` file
3. Start with `docker-compose up -d`
4. Visit http://localhost:8000
5. Create your account
6. Start playing!

---

**Enjoy your containerized Superbook MMO! 🐳⏰📜✨**

