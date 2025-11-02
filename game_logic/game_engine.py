"""Core game engine for the Superbook Time Travel Adventure"""
from utils.database import Database
from utils.ai_storyteller import AIStoryteller
import time

class GameEngine:
    def __init__(self):
        """Initialize the game engine"""
        self.db = Database()
        self.ai = AIStoryteller()
        self.current_player = None
        self.current_story = None
        self.player_choices = []
        
    def register_player(self, name):
        """Register a new player or load existing"""
        self.current_player = name
        stats = self.db.get_player_stats(name)
        return stats
    
    def get_player_stats(self):
        """Get current player statistics"""
        if not self.current_player:
            return None
        return self.db.get_player_stats(self.current_player)
    
    def get_available_stories(self):
        """Get stories available for the current player"""
        # Get all stories (since we have comprehensive Bible coverage now)
        cursor = self.db.conn.cursor()
        cursor.execute('SELECT * FROM stories ORDER BY id LIMIT 100')
        stories = [dict(row) for row in cursor.fetchall()]
        return stories
    
    def select_story(self, story_id, player_name=None):
        """Select a Bible story to explore"""
        story = self.db.get_story_by_id(story_id)
        if story:
            self.current_story = story
            self.player_choices = []
            if player_name:
                self.current_player = player_name
            return True
        return False
    
    def play_story(self):
        """Play through the current Bible story"""
        if not self.current_story:
            return None
        
        # Generate story introduction
        intro = self.ai.generate_story_intro(self.current_story)
        
        # Play through story phases
        story_data = {
            'intro': intro,
            'choices': [],
            'consequences': [],
            'conclusion': None,
            'score': 0
        }
        
        # Simulate story progression with choices
        for i in range(3):  # 3 decision points per story
            context = f"{self.current_story['description']} - Part {i+1}"
            situation = f"You encounter a critical moment in the story..."
            
            choices = self.ai.generate_choices(context, situation)
            
            # Present choices to player
            choice_data = {
                'choices_text': choices,
                'player_selection': None
            }
            
            # For now, simulate selection - in real game this would be user input
            # In actual gameplay, this would be handled by UI
            
            story_data['choices'].append(choice_data)
        
        return story_data
    
    def make_choice(self, choice_letter):
        """Record a player's choice"""
        if len(self.player_choices) == 0:
            self.player_choices = []
        self.player_choices.append(choice_letter)
        return True
    
    def calculate_score(self):
        """Calculate player's score for the current story"""
        # Base score
        base_score = 50
        
        # Bonus for making choices
        choice_bonus = len(self.player_choices) * 10
        
        # Bonus for biblical wisdom (simplified)
        wisdom_bonus = 30
        
        total = min(base_score + choice_bonus + wisdom_bonus, 100)
        return total
    
    def complete_story(self):
        """Complete the current story and save progress"""
        if not self.current_story or not self.current_player:
            return False
        
        score = self.calculate_score()
        
        # Generate conclusion
        conclusion = self.ai.generate_story_conclusion(
            self.current_story, 
            self.player_choices, 
            score
        )
        
        # Save progress
        wisdom_level = (score // 20) + 1
        faith_level = (score // 25) + 1
        
        self.db.save_progress(
            self.current_player,
            self.current_story['id'],
            True,
            self.player_choices,
            score,
            wisdom_level,
            faith_level
        )
        
        # Update stats
        self.db.update_player_stats(
            self.current_player,
            stories_completed=1,
            knowledge_points=score,
            time_travel_count=1
        )
        
        return {
            'conclusion': conclusion,
            'score': score,
            'wisdom_level': wisdom_level,
            'faith_level': faith_level
        }
    
    def get_next_stories(self):
        """Get the next available stories after completion"""
        return self.get_available_stories()
    
    def close(self):
        """Clean up game engine"""
        if self.db:
            self.db.close()

