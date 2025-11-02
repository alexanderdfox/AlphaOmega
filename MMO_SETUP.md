# Superbook MMO - Setup Guide

## Complete Setup Instructions

### Step 1: Python Installation

Make sure you have Python 3.8 or higher:

**macOS/Linux:**
```bash
python3 --version
```

**Windows:**
```bash
python --version
```

If not installed, download from https://www.python.org/

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

Or on some systems:
```bash
pip3 install -r requirements.txt
```

This will install:
- Flask (web framework)
- Flask-SocketIO (WebSocket support)
- Flask-Login (authentication)
- Flask-Bcrypt (password hashing)
- OpenAI (AI integration)
- Eventlet (async support)

### Step 3: Configure Environment

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY=your_openai_api_key_here
SECRET_KEY=superbook-mmo-secret-key-change-in-production
```

**Getting OpenAI API Key:**
1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Create a new API key
4. Copy and paste into `.env`

### Step 4: Run the Server

**macOS/Linux:**
```bash
./run.sh
```

Or directly:
```bash
python3 app.py
```

**Windows:**
```bash
run.bat
```

Or directly:
```bash
python app.py
```

### Step 5: Open in Browser

Navigate to:
```
http://localhost:8000
```

## Testing the Installation

### 1. Check Server Starts

You should see (if running with Python directly):
```
Running on http://127.0.0.1:5000
 * Debug mode: on
```

With Docker it will show:
```
Running on http://0.0.0.0:5000
```

### 2. Visit Home Page

You should see the Superbook MMO home page with logo and features.

### 3. Create Account

- Click "Create Account"
- Enter username and password
- Submit

### 4. Log In

- Enter credentials
- You should be redirected to the game

### 5. Test Game Features

- Select an era (e.g., "Creation Era")
- Choose a story
- Make choices
- Check chat functionality

## Troubleshooting

### Port Already in Use

If port is taken (Docker default is 8000, Python direct is 5000):
```python
# For Docker, edit docker-compose.yml:
ports:
  - "9000:5000"

# For Python, edit app.py:
socketio.run(app, host='0.0.0.0', port=8000, debug=True)
```

### OpenAI API Errors

**Error: "OPENAI_API_KEY not found"**
- Check `.env` file exists
- Verify API key is correct
- No quotes around the key value

**Error: "Rate limit exceeded"**
- You're hitting OpenAI rate limits
- Wait or upgrade your OpenAI plan

**Error: "Invalid API key"**
- API key may be wrong
- Check for extra spaces
- Get a new key from OpenAI dashboard

### Database Errors

**Error: "Database locked"**
- Another instance may be running
- Close all terminals/processes
- Delete `superbook_mmo.db` and restart

**Error: "Table doesn't exist"**
- Delete `superbook_mmo.db`
- Delete `data/crawler_database.db`
- Restart server (will recreate)

### Socket/Connection Issues

**Error: "WebSocket connection failed"**
- Ensure Flask-SocketIO is installed
- Check firewall settings
- Try a different browser

**Players not seeing chat**
- Check browser console for errors
- Verify WebSocket connection is established
- Refresh the page

### Dependency Issues

**Error: "Module not found"**
```bash
pip install --upgrade flask flask-socketio openai
```

**Error: "Eventlet not found"**
```bash
pip install eventlet
```

**Python version too old**
- Requires Python 3.8+
- Update Python to latest version

## Production Deployment

### For Heroku

1. Create `Procfile`:
```
web: python app.py
```

2. Add buildpack:
```bash
heroku buildpacks:set heroku/python
```

3. Set environment variables:
```bash
heroku config:set OPENAI_API_KEY=your_key
heroku config:set SECRET_KEY=strong_random_secret
```

4. Deploy:
```bash
git push heroku main
```

### For DigitalOcean

1. Use Gunicorn with eventlet:
```bash
pip install gunicorn
gunicorn -k eventlet -w 1 app:app
```

2. Set up nginx reverse proxy
3. Configure SSL with Let's Encrypt

### Environment Variables for Production

```bash
OPENAI_API_KEY=your_production_key
SECRET_KEY=generate_strong_random_secret
FLASK_ENV=production
DEBUG=False
```

Generate strong secret:
```python
import secrets
print(secrets.token_hex(32))
```

## Multiplayer Testing

### Test with Multiple Players

1. Open browser 1: `http://localhost:8000` (Docker) or `http://localhost:5000` (Python direct)
2. Open browser 2 (incognito): Same URL as above
3. Create separate accounts
4. Both should see each other online
5. Chat between browsers

### Network Play (LAN)

1. Find your local IP: `ipconfig` (Windows) or `ifconfig` (macOS/Linux)
2. Edit `app.py`:
```python
socketio.run(app, host='0.0.0.0', port=5000, debug=True)
```
3. Access from other devices:
```
http://192.168.1.X:5000
```

## Performance Optimization

### Database Optimization

```python
# In database.py
PRAGMA journal_mode=WAL
PRAGMA synchronous=NORMAL
```

### Caching

Consider adding:
```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})
```

### Load Balancing

For high traffic:
- Use Redis for shared state
- Deploy multiple app instances
- Use nginx load balancer

## Security Checklist

- [ ] Strong SECRET_KEY in production
- [ ] HTTPS enabled (SSL certificate)
- [ ] API keys secured
- [ ] Password hashing working
- [ ] SQL injection protection (using ORM)
- [ ] XSS protection (Flask escaping)
- [ ] Rate limiting on API
- [ ] Input validation
- [ ] Error messages don't leak info

## Support

If you encounter issues:

1. Check browser console (F12)
2. Check server logs
3. Verify all dependencies installed
4. Ensure Python version is 3.8+
5. Check `.env` file configuration

## Next Steps

After setup:
1. Create your account
2. Explore biblical eras
3. Try custom verse feature
4. Invite friends to play
5. Form a guild
6. Complete stories together

Enjoy your biblical MMO adventure! ⏰📜✨

