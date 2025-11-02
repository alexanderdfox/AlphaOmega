@echo off
echo Starting Superbook MMO...
echo.

if not exist .env (
    echo .env file not found!
    echo Creating from template...
    copy .env.example .env
    echo.
    echo Please edit .env and add your OpenAI API key
    pause
)

echo Installing dependencies...
pip install -r requirements.txt

if not exist data mkdir data

echo.
echo Starting server on http://localhost:5000
echo Press Ctrl+C to stop
echo.

python app.py

