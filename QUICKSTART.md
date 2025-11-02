# Quick Start Guide

Get up and running with Superbook Time Travel Adventure in 5 minutes!

## Step 1: Install Python

Make sure you have Python 3.8 or higher installed:

```bash
python3 --version
```

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 3: Get OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Create a new API key
4. Copy the key

## Step 4: Run Setup

```bash
python setup.py
```

Enter your OpenAI API key when prompted.

## Step 5: Play!

```bash
python game.py
```

## First Game Session

1. Enter your name when prompted
2. Browse through biblical eras
3. Select a story (try "The Creation of the World")
4. Read the AI-generated introduction
5. Make choices (A, B, or C)
6. Watch your score and progress
7. Unlock more stories!

## Tips

- **Start with Creation Era**: Begin your journey at the beginning
- **Read Carefully**: Stories contain educational content
- **Choose Wisely**: Decisions affect your score
- **Check Stats**: Monitor your progress
- **Explore All Eras**: Each has unique lessons

## Troubleshooting

### "Python not found"
Use `python3` instead of `python`

### "OPENAI_API_KEY not found"
Make sure `.env` file exists in project root with:
```
OPENAI_API_KEY=your_key_here
```

### "Module not found"
Reinstall dependencies:
```bash
pip install -r requirements.txt
```

### Terminal colors not working
Install colorama:
```bash
pip install colorama
```

## Next Steps

- Read GAMEPLAY.md for detailed mechanics
- Read PROJECT_SUMMARY.md for technical details
- Explore all 18+ Bible stories
- Track your statistics

Enjoy your journey through biblical history! 🌟

