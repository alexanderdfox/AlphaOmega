# Superbook MMO - Biblical Time Travel Adventure

An interactive, browser-based MMO game inspired by the Superbook series, where players journey through infinite biblical adventures with friends.

## Features

- 🌐 **Browser-Based**: Play in any modern web browser
- 👥 **MMO Experience**: Real-time multiplayer with chat and guilds
- ✨ **Infinite Adventures**: AI-generated stories from any Bible verse
- 📜 **Text Adventure**: Classic text-based gameplay enhanced with AI
- ⏰ **Time Travel**: Visit any moment in biblical history
- 🎮 **Progression**: Grow in wisdom and faith as you complete stories

## Quick Start

### 🐳 Docker (Recommended)

**Easiest way to get started!**

1. **Install Docker** ([Get Docker](https://docs.docker.com/get-docker/))

2. **Run with Docker**
   ```bash
   # Quick start script
   ./run-docker.sh
   
   # Or manually
   docker-compose up -d
   ```

3. **Open in Browser**
   ```
   http://localhost:8000
   ```

**🔒 Security:** See [README_SECURITY.md](README_SECURITY.md) for securing your Docker keys and secrets.

See [DOCKER_SETUP.md](DOCKER_SETUP.md) for detailed Docker instructions.

### 🐍 Python Installation

1. **Install Python 3.8+**

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set Up Environment**
   ```bash
   # Create .env file with your OpenAI API key
   echo "OPENAI_API_KEY=your_key_here" > .env
   ```

4. **Run the Server**
   ```bash
   python app.py
   ```

5. **Open in Browser**
   ```
   http://localhost:8000
   ```

## Features in Detail

### 🎮 MMO Features

- **Real-time Chat**: Talk with other players exploring biblical history
- **Player Stats**: Track your wisdom, faith, and progress
- **Online Players**: See who's currently playing
- **Guilds & Teams**: Form communities with friends
- **Achievements**: Share your story completions with others

### 📖 Bible Stories

Travel through 7 major biblical eras:
- Creation Era
- Early History
- Exodus
- Promised Land
- United Kingdom
- Gospels
- Early Church

Plus infinite custom adventures from any Bible verse!

### 🤖 AI-Powered

- Dynamic storytelling
- Context-aware narratives
- Interactive choices that affect outcomes
- Infinite story generation from any Bible reference

## Architecture

```
app.py                 # Flask web server
├── models/           # User and guild models
├── game_logic/       # Core game mechanics
├── utils/            # Database and AI integration
├── templates/        # HTML templates
└── static/           # CSS and JavaScript
    ├── css/         # Styles
    └── js/          # Client-side logic
```

## Technology Stack

- **Backend**: Flask, Flask-SocketIO
- **Database**: SQLite3
- **AI**: OpenAI GPT-4o-mini
- **Frontend**: HTML5, CSS3, JavaScript
- **Real-time**: WebSockets
- **Containerization**: Docker, Docker Compose

## Configuration

### Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
SECRET_KEY=your_secret_key_for_sessions
```

**Note:** For Docker, these are automatically loaded from `.env` file. See [DOCKER_SETUP.md](DOCKER_SETUP.md) for details.

### Database

The database is automatically created on first run:
- `superbook_mmo.db` - User data, guilds, progress
- `data/crawler_database.db` - Bible stories

## Gameplay

1. **Create Account**: Register for free
2. **Choose Era**: Pick a biblical era to explore
3. **Select Story**: Browse available adventures
4. **Make Choices**: Face decisions that affect outcomes
5. **Earn Points**: Grow in wisdom and faith
6. **Chat**: Interact with other players
7. **Custom Verse**: Travel to any Bible reference with AI generation

## Development

### Project Structure

```
.
├── app.py                    # Main Flask app
├── models/                   # Database models
│   └── user.py
├── game_logic/               # Game engine
│   ├── game_engine.py
│   └── bible_loader.py
├── utils/                    # Utilities
│   ├── database.py
│   └── ai_storyteller.py
├── templates/                # HTML templates
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── game.html
├── static/                   # Static files
│   ├── css/
│   └── js/
└── data/                     # Data files
```

### Running for Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run with auto-reload
python app.py
```

### Database Management

The database is managed automatically. To reset:

```bash
rm superbook_mmo.db
python app.py  # Will recreate database
```

## Educational Value

- Learn biblical chronology
- Understand historical context
- Apply moral principles
- Experience God's character through stories
- Build faith and wisdom

## Contributing

Contributions welcome! Areas for improvement:
- More Bible stories
- Visual enhancements
- Additional MMO features
- Mobile optimization
- Translation support

## License

Educational project inspired by Superbook.
Free for personal and educational use.

## Credits

Inspired by the Superbook TV series created by CBN.

## Support

For issues or questions, please check the documentation or open an issue on GitHub.

---

**Start your biblical journey today! ⏰📜✨**
