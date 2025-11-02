#!/usr/bin/env python3
"""
Superbook MMO - Browser-based Biblical Time Travel MMO
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_socketio import SocketIO, emit, join_room, leave_room
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import os
import json
import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our modules
from game_logic.game_engine import GameEngine
from game_logic.bible_loader import BibleLoader
from game_logic.comprehensive_bible_loader import ComprehensiveBibleLoader
from utils.ai_storyteller import AIStoryteller
from utils.database import Database
from models.user import User, db

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'superbook-mmo-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///superbook_mmo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Game state
game_engine = GameEngine()
ai_storyteller = AIStoryteller()
active_players = {}
shared_world = {
    'players': {},
    'current_era': 'Creation',
    'active_stories': {},
    'chat_messages': []
}

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def initialize_game():
    """Initialize game on first request"""
    # Load Bible stories if database is empty
    try:
        loader = ComprehensiveBibleLoader()
        db = Database()
        cursor = db.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM stories")
        db_count = cursor.fetchone()[0]
        if db_count == 0:
            print("Loading comprehensive Bible stories for Protestant and Catholic faiths...")
            loader.load_all_stories()
        else:
            print(f"Database already has {db_count} stories")
        loader.close()
        db.close()
    except Exception as e:
        # Database not initialized yet - load stories
        print(f"Initializing database: {e}")
        loader = ComprehensiveBibleLoader()
        loader.load_all_stories()
        loader.close()

@app.route('/')
def index():
    """Home page"""
    if current_user.is_authenticated:
        return redirect(url_for('game'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if current_user.is_authenticated:
        return redirect(url_for('game'))
    
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user, remember=True)
            return jsonify({'success': True, 'redirect': url_for('game')})
        
        return jsonify({'success': False, 'message': 'Invalid username or password'})
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if current_user.is_authenticated:
        return redirect(url_for('game'))
    
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        email = data.get('email', '')
        
        if User.query.filter_by(username=username).first():
            return jsonify({'success': False, 'message': 'Username already exists'})
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        login_user(user, remember=True)
        
        return jsonify({'success': True, 'redirect': url_for('game')})
    
    return render_template('register.html')

@app.route('/game')
@login_required
def game():
    """Main game page"""
    return render_template('game.html', username=current_user.username)

@app.route('/logout')
@login_required
def logout():
    """Logout"""
    logout_user()
    return redirect(url_for('index'))

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    """Password reset request"""
    if current_user.is_authenticated:
        return redirect(url_for('game'))
    
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        
        user = User.query.filter_by(username=username).first()
        if user:
            # In production, send email. For now, return success
            return jsonify({'success': True, 'message': 'If an account exists, a reset link has been sent'})
        
        # Don't reveal if user exists
        return jsonify({'success': True, 'message': 'If an account exists, a reset link has been sent'})
    
    return render_template('forgot_password.html')

@app.route('/reset-password', methods=['GET', 'POST'])
def reset_password():
    """Reset password (simplified - no token system in this version)"""
    if current_user.is_authenticated:
        return redirect(url_for('game'))
    
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        new_password = data.get('new_password')
        confirm_password = data.get('confirm_password')
        
        if not new_password or new_password != confirm_password:
            return jsonify({'success': False, 'message': 'Passwords do not match'})
        
        user = User.query.filter_by(username=username).first()
        if user:
            user.password_hash = generate_password_hash(new_password)
            db.session.commit()
            return jsonify({'success': True, 'message': 'Password reset successfully. Please log in.'})
        
        return jsonify({'success': False, 'message': 'User not found'})
    
    return render_template('reset_password.html')

@app.route('/api/account/delete', methods=['POST'])
@login_required
def delete_account():
    """Delete user account and all associated data"""
    try:
        # Delete player progress
        game_engine.db.conn.execute(
            'DELETE FROM player_progress WHERE player_name = ?',
            (current_user.username,)
        )
        
        # Delete character stats
        game_engine.db.conn.execute(
            'DELETE FROM character_stats WHERE player_name = ?',
            (current_user.username,)
        )
        game_engine.db.conn.commit()
        
        # Delete from active players if present
        if current_user.username in active_players:
            del active_players[current_user.username]
        
        # Delete user from database
        db.session.delete(current_user)
        db.session.commit()
        logout_user()
        
        return jsonify({'success': True, 'message': 'Account deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error deleting account: {str(e)}'})

@app.route('/api/admin/delete-all-users', methods=['POST'])
@login_required
def delete_all_users_admin():
    """Delete all users (admin function) - dangerous!"""
    try:
        # Security: Only allow if environment variable is set
        if os.environ.get('ALLOW_DELETE_ALL_USERS') != 'true':
            return jsonify({'success': False, 'message': 'This function is disabled'})
        
        # Delete all user progress
        game_engine.db.conn.execute('DELETE FROM player_progress')
        game_engine.db.conn.execute('DELETE FROM character_stats')
        game_engine.db.conn.commit()
        
        # Delete all users
        User.query.delete()
        db.session.commit()
        
        # Clear active players
        active_players.clear()
        logout_user()
        
        return jsonify({'success': True, 'message': 'All users deleted successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/api/player/stats')
@login_required
def player_stats():
    """Get player statistics"""
    # Get stats directly from database
    stats = game_engine.db.get_player_stats(current_user.username)
    return jsonify(stats if stats else {})

@app.route('/api/world/info')
@login_required
def world_info():
    """Get world information"""
    return jsonify({
        'active_players': len(active_players),
        'current_era': shared_world['current_era'],
        'online_users': list(active_players.keys())
    })

@app.route('/api/stories/available')
@login_required
def available_stories():
    """Get available stories"""
    stories = game_engine.get_available_stories()
    return jsonify(stories)

@app.route('/api/story/<int:story_id>/start', methods=['POST'])
@login_required
def start_story(story_id):
    """Start a Bible story"""
    if game_engine.select_story(story_id, current_user.username):
        story = game_engine.current_story
        intro = ai_storyteller.generate_story_intro(story)
        return jsonify({
            'success': True,
            'story': story,
            'intro': intro
        })
    return jsonify({'success': False, 'message': 'Story not found'})

@socketio.on('connect')
def on_connect():
    if not current_user.is_authenticated:
        return False
    """Handle player connection"""
    print(f"Player connected: {current_user.username}")
    active_players[current_user.username] = {
        'user': current_user.username,
        'connected_at': datetime.now().isoformat(),
        'current_story': None
    }
    join_room('global')
    
    # Emit player joined to all
    emit('player_joined', {
        'player': current_user.username,
        'online_count': len(active_players)
    }, room='global')

@socketio.on('disconnect')
def on_disconnect():
    if not current_user.is_authenticated:
        return
    """Handle player disconnection"""
    print(f"Player disconnected: {current_user.username}")
    if current_user.username in active_players:
        del active_players[current_user.username]
    leave_room('global')
    
    # Emit player left to all
    emit('player_left', {
        'player': current_user.username,
        'online_count': len(active_players)
    }, room='global')

@socketio.on('chat_message')
def handle_chat(message):
    if not current_user.is_authenticated:
        return False
    """Handle chat messages"""
    chat_data = {
        'player': current_user.username,
        'message': message['text'],
        'timestamp': datetime.now().isoformat()
    }
    shared_world['chat_messages'].append(chat_data)
    
    # Keep only last 100 messages
    if len(shared_world['chat_messages']) > 100:
        shared_world['chat_messages'] = shared_world['chat_messages'][-100:]
    
    emit('chat_message', chat_data, room='global')

@socketio.on('request_choices')
def handle_choices_request(data):
    if not current_user.is_authenticated:
        return False
    """Generate choices for player"""
    context = data.get('context', '')
    situation = data.get('situation', '')
    
    choices = ai_storyteller.generate_choices(context, situation)
    emit('choices_response', {'choices': choices})

@socketio.on('submit_choice')
def handle_choice_submit(data):
    if not current_user.is_authenticated:
        return False
    """Handle player choice"""
    choice = data.get('choice', '')
    context = data.get('context', '')
    
    game_engine.make_choice(choice)
    consequence = ai_storyteller.generate_consequence(choice, context)
    
    # Generate image based on observation
    image_url = None
    if game_engine.current_story:
        image_url = ai_storyteller.generate_observation_image(
            game_engine.current_story['title'],
            consequence
        )
    
    emit('consequence', {'consequence': consequence, 'image_url': image_url})

@socketio.on('complete_story')
def handle_story_complete(data):
    if not current_user.is_authenticated:
        return False
    """Handle story completion"""
    result = game_engine.complete_story()
    if result:
        emit('story_complete', {
            'conclusion': result['conclusion'],
            'score': result['score'],
            'wisdom': result['wisdom_level'],
            'faith': result['faith_level']
        })
        
        # Notify all players
        emit('player_progress', {
            'player': current_user.username,
            'achievement': f"Completed {game_engine.current_story['title']}"
        }, room='global')

@socketio.on('request_story_generation')
def handle_story_generation(data):
    if not current_user.is_authenticated:
        return False
    """Generate a new Bible story on the fly"""
    book = data.get('book', '')
    chapter = data.get('chapter', '')
    custom_context = data.get('context', '')
    
    # Generate story using AI
    story_context = f"Generate a story from {book} chapter {chapter}. {custom_context}"
    intro = ai_storyteller.generate_story_intro({
        'title': f"{book} Chapter {chapter}",
        'book': book,
        'chapter_start': chapter,
        'description': custom_context,
        'characters': 'Various biblical characters',
        'era': 'Custom',
        'moral_lesson': 'To be discovered',
        'game_hints': 'Use wisdom and faith'
    })
    
    emit('generated_story', {
        'intro': intro,
        'book': book,
        'chapter': chapter
    })

if __name__ == '__main__':
    # Initialize database
    with app.app_context():
        db.create_all()
        # Add denomination_preference column if it doesn't exist (migration)
        try:
            conn = sqlite3.connect('instance/superbook_mmo.db')
            conn.execute('ALTER TABLE users ADD COLUMN denomination_preference TEXT DEFAULT "Both"')
            conn.commit()
            conn.close()
        except:
            pass  # Column already exists
    
    # Initialize game
    initialize_game()
    
    # Run the server
    # Note: Docker maps host port 8000 to container port 5000
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)

