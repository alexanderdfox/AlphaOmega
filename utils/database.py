"""Database manager for storing Bible stories and game progress"""
import sqlite3
import os
from datetime import datetime
import threading

class Database:
    def __init__(self, db_path="data/crawler_database.db"):
        """Initialize database connection"""
        # Ensure data directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self.db_path = db_path
        # Use thread-local storage for SQLite
        self.local = threading.local()
        # Create initial connection for setup
        self.init_db()
    
    @property
    def conn(self):
        """Get thread-local database connection"""
        if not hasattr(self.local, 'conn'):
            self.local.conn = sqlite3.connect(self.db_path, check_same_thread=False)
            self.local.conn.row_factory = sqlite3.Row
        return self.local.conn
    
    def init_db(self):
        """Initialize database tables"""
        # Use temp connection for initialization
        temp_conn = sqlite3.connect(self.db_path, check_same_thread=False)
        cursor = temp_conn.cursor()
        
        # Stories table - comprehensive Bible events
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS stories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                era TEXT NOT NULL,
                book TEXT NOT NULL,
                chapter_start INTEGER,
                chapter_end INTEGER,
                description TEXT,
                characters TEXT,
                key_verses TEXT,
                moral_lesson TEXT,
                game_hints TEXT,
                unlock_order INTEGER,
                denomination TEXT DEFAULT 'Both',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Add denomination column if it doesn't exist (for existing databases)
        try:
            cursor.execute('ALTER TABLE stories ADD COLUMN denomination TEXT DEFAULT "Both"')
        except:
            pass  # Column already exists
        
        # Player progress
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS player_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL,
                story_id INTEGER,
                completed BOOLEAN DEFAULT 0,
                choices_made TEXT,
                score INTEGER DEFAULT 0,
                wisdom_level INTEGER DEFAULT 1,
                faith_level INTEGER DEFAULT 1,
                visited_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (story_id) REFERENCES stories (id)
            )
        ''')
        
        # Character stats
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS character_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT UNIQUE NOT NULL,
                total_verses_read INTEGER DEFAULT 0,
                stories_completed INTEGER DEFAULT 0,
                time_travel_count INTEGER DEFAULT 0,
                knowledge_points INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        temp_conn.commit()
        temp_conn.close()
    
    def add_bible_story(self, title, era, book, chapter_start, chapter_end, 
                       description, characters, key_verses, moral_lesson, 
                       game_hints, unlock_order, denomination='Both'):
        """Add a Bible story to the database"""
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO stories (title, era, book, chapter_start, chapter_end,
                               description, characters, key_verses, moral_lesson,
                               game_hints, unlock_order, denomination)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (title, era, book, chapter_start, chapter_end, description, 
              characters, key_verses, moral_lesson, game_hints, unlock_order, denomination))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_stories_by_era(self, era):
        """Get all stories for a specific era"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM stories WHERE era = ? ORDER BY unlock_order', (era,))
        return [dict(row) for row in cursor.fetchall()]
    
    def get_story_by_id(self, story_id):
        """Get a specific story by ID"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM stories WHERE id = ?', (story_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def get_available_stories(self, completed_story_ids):
        """Get stories available for play based on completion"""
        if not completed_story_ids:
            # First story in each era
            cursor = self.conn.cursor()
            cursor.execute('''
                SELECT * FROM stories 
                WHERE unlock_order = 1 
                ORDER BY id
            ''')
        else:
            # Stories unlocked by completed ones
            cursor = self.conn.cursor()
            placeholders = ','.join(['?'] * len(completed_story_ids))
            cursor.execute(f'''
                SELECT * FROM stories 
                WHERE unlock_order <= (
                    SELECT MAX(unlock_order) + 1 FROM stories WHERE id IN ({placeholders})
                )
                ORDER BY era, unlock_order
            ''', completed_story_ids)
        return [dict(row) for row in cursor.fetchall()]
    
    def save_progress(self, player_name, story_id, completed, choices_made, score, 
                     wisdom_level, faith_level):
        """Save player progress"""
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO player_progress (player_name, story_id, completed, choices_made,
                                       score, wisdom_level, faith_level)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (player_name, story_id, completed, str(choices_made), score, 
              wisdom_level, faith_level))
        self.conn.commit()
        return cursor.lastrowid
    
    def get_player_stats(self, player_name):
        """Get player statistics"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM character_stats WHERE player_name = ?', (player_name,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        # Create new entry
        cursor.execute('''
            INSERT INTO character_stats (player_name) VALUES (?)
        ''', (player_name,))
        self.conn.commit()
        return self.get_player_stats(player_name)
    
    def update_player_stats(self, player_name, **kwargs):
        """Update player statistics"""
        cursor = self.conn.cursor()
        set_clause = ', '.join([f"{key} = {key} + ?" for key in kwargs.keys()])
        cursor.execute(f'UPDATE character_stats SET {set_clause} WHERE player_name = ?',
                      list(kwargs.values()) + [player_name])
        self.conn.commit()
    
    def close(self):
        """Close database connection"""
        if hasattr(self.local, 'conn'):
            self.local.conn.close()
