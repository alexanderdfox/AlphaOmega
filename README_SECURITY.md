# Quick Security Guide

## 🔒 Protecting Your Docker Keys & Secrets

### The Problem
You need to store Docker credentials and API keys securely without exposing them.

### ✅ Secure Solutions

#### Option 1: .env File (Recommended)

1. Create `.env` file (already in .gitignore):
   ```bash
   cat > .env << EOF
   OPENAI_API_KEY=your_real_key_here
   SECRET_KEY=your_secure_secret
   EOF
   ```

2. Use with Docker:
   ```bash
   docker-compose up -d
   ```
   Secrets automatically loaded from `.env`

#### Option 2: Docker Login

For Docker Hub private images:

```bash
# Login once - credentials stored securely
docker login

# Use images normally
docker-compose up -d
```

Credentials stored in: `~/.docker/config.json`

#### Option 3: Environment Variables

```bash
# Set secrets in shell (not committed to code)
export OPENAI_API_KEY=sk-...
export SECRET_KEY=...

# Run Docker
docker-compose up -d
```

#### Option 4: Docker Secrets File (Advanced)

1. Create `docker-secrets.yml`:
   ```bash
   cp docker-secrets.example.yml docker-secrets.yml
   nano docker-secrets.yml  # Add real secrets
   ```

2. Use it:
   ```bash
   docker-compose -f docker-secrets.yml up
   ```

3. **Never commit `docker-secrets.yml`!** (already in .gitignore)

### ✅ What's Protected

**Already in `.gitignore`:**
- ✅ `.env` - Your secrets file
- ✅ `.env.*` - All environment files
- ✅ `docker-secrets.yml` - Docker secrets
- ✅ `*.secrets` - Any secrets file
- ✅ `data/` - Database files
- ✅ `*.pem`, `*.key` - Certificate files
- ✅ `credentials.json` - Credential files

### 🚨 Common Mistakes

**❌ DON'T:**
- Commit `.env` files
- Put secrets in docker-compose.yml
- Share secrets via email
- Store secrets in code comments

**✅ DO:**
- Use `.env` files
- Rotate keys regularly
- Use strong passwords
- Enable 2FA on Docker Hub
- Review `.gitignore` regularly

### 🔐 Quick Setup

```bash
# 1. Create secure .env
./run-docker.sh  # Prompts for keys safely

# OR manually:
cp .env.example .env
nano .env  # Add real secrets

# 2. Secure permissions
chmod 600 .env

# 3. Run with Docker
docker-compose up -d

# 4. Verify no secrets exposed
docker-compose config | grep -E "(OPENAI|SECRET)"
```

### 📋 Security Checklist

- [ ] `.env` created with real keys
- [ ] `.env` has `chmod 600` permissions
- [ ] `.env` is NOT in git
- [ ] Docker Hub 2FA enabled
- [ ] Strong SECRET_KEY generated
- [ ] API keys rotated regularly
- [ ] Secrets not in docker-compose.yml
- [ ] Logs don't contain secrets

### 🆘 If Secrets Exposed

1. **Immediately rotate** all exposed keys
2. **Remove** secrets from git history:
   ```bash
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch .env" \
     --prune-empty --tag-name-filter cat -- --all
   ```
3. **Force push** (if not public):
   ```bash
   git push origin --force --all
   ```

### 📚 More Help

- Full security guide: [SECURITY.md](SECURITY.md)
- Docker setup: [DOCKER_SETUP.md](DOCKER_SETUP.md)
- Docker secrets: [docker-secrets.example.yml](docker-secrets.example.yml)

---

**Remember: Security is everyone's responsibility!** 🔒

