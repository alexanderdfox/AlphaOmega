# Troubleshooting Blank Page Issue

## Quick Fixes

### 1. Hard Refresh Browser
**Mac:** `Cmd + Shift + R`  
**Windows/Linux:** `Ctrl + Shift + F5` or `Ctrl + Shift + R`

### 2. Clear Browser Cache
- Chrome/Edge: Settings → Privacy → Clear browsing data
- Firefox: Settings → Privacy & Security → Clear Data
- Safari: Safari → Preferences → Advanced → Show Develop menu → Empty Caches

### 3. Try Incognito/Private Mode
Open http://localhost:8000 in:
- Chrome: `Ctrl+Shift+N` (Windows) or `Cmd+Shift+N` (Mac)
- Firefox: `Ctrl+Shift+P` (Windows) or `Cmd+Shift+P` (Mac)
- Safari: `Cmd+Shift+N`

### 4. Check Browser Console
1. Press `F12` to open Developer Tools
2. Go to "Console" tab
3. Look for any red error messages

### 5. Restart Docker Container
```bash
docker-compose restart
```

### 6. Rebuild Container
```bash
docker-compose down
docker-compose up -d --build
```

## Server Status Check

The server is working correctly. To verify:

```bash
# Check container status
docker-compose ps

# Should show: "Up" and "healthy"

# Test HTTP response
curl http://localhost:8000

# Should return HTML content
```

## Common Issues

### Port Conflict
If port 8000 is in use:
```bash
# Check what's using port 8000
lsof -i :8000  # Mac/Linux
netstat -ano | findstr :8000  # Windows

# Change port in docker-compose.yml
ports:
  - "8001:5000"  # Use 8001 instead
```

### Firewall Issues
Make sure Docker has network access:
```bash
# Allow Docker in firewall
# Mac: System Preferences → Security → Firewall → Docker
# Windows: Windows Defender → Allow an app → Docker
```

### Browser Compatibility
Requires modern browser:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Still Not Working?

### Check Logs
```bash
# View container logs
docker-compose logs -f superbook-mmo

# Look for errors like:
# - Import errors
# - Database errors
# - Template errors
```

### Manual Test
```bash
# Test from command line
curl http://localhost:8000

# Should return HTML starting with:
# <!DOCTYPE html>
```

### Database Issues
If database is corrupted:
```bash
# Reset database
docker-compose down
rm -rf data/
docker-compose up -d
```

### Environment Variables
Make sure .env file exists:
```bash
# Check .env file
cat .env

# Should show:
# OPENAI_API_KEY=...
# SECRET_KEY=...
```

## Success Indicators

You should see:
- ✅ "Up" status in `docker-compose ps`
- ✅ HTTP 200 response
- ✅ HTML content with "Superbook MMO" title
- ✅ No errors in logs
- ✅ CSS/JS files loading

## Get Help

If still having issues:
1. Share browser console errors
2. Share docker logs: `docker-compose logs > logs.txt`
3. Check server version: `docker --version`
4. Try different browser

---

**Most Common Fix: Hard refresh your browser!**

