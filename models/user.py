"""User model for MMO game"""
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User model for authentication and profiles"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120))
    password_hash = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    
    # Game stats
    total_stories_completed = db.Column(db.Integer, default=0)
    total_knowledge_points = db.Column(db.Integer, default=0)
    total_wisdom_level = db.Column(db.Integer, default=1)
    total_faith_level = db.Column(db.Integer, default=1)
    total_time_travels = db.Column(db.Integer, default=0)
    
    # Faith preference
    denomination_preference = db.Column(db.String(20), default='Both')
    
    # Social features
    guild_id = db.Column(db.Integer, db.ForeignKey('guilds.id'), nullable=True)
    avatar_url = db.Column(db.String(200))
    
    def __repr__(self):
        return f'<User {self.username}>'

class Guild(db.Model):
    """Guild/Team model for multiplayer features"""
    __tablename__ = 'guilds'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    leader_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    
    # Stats
    total_stories_completed = db.Column(db.Integer, default=0)
    total_knowledge_points = db.Column(db.Integer, default=0)
    
    members = db.relationship('User', backref='guild', foreign_keys=[User.guild_id])
    leader = db.relationship('User', foreign_keys=[leader_id])
    
    def __repr__(self):
        return f'<Guild {self.name}>'

