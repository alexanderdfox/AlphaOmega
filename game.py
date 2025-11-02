#!/usr/bin/env python3
"""
Superbook Time Travel Adventure
A Bible-based interactive game inspired by the Superbook TV series
"""

import sys
import os

# Add paths for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from game_logic.game_engine import GameEngine
from game_logic.bible_loader import BibleLoader
from ui.game_ui import GameUI

def initialize_game():
    """Initialize game and load Bible data"""
    print("Initializing Superbook Adventure...")
    
    # Load Bible stories
    loader = BibleLoader()
    loader.load_all_stories()
    loader.close()
    
    print("Game ready!\n")

def main():
    """Main game loop"""
    # Initialize game
    initialize_game()
    
    # Create game components
    engine = GameEngine()
    ui = GameUI()
    
    # Show welcome
    ui.show_logo()
    
    current_player = None
    
    # Main menu loop
    while True:
        ui.show_main_menu()
        choice = ui.get_input()
        
        if choice is None:
            break
        
        if choice == '1':  # Start New Adventure
            ui.clear_screen()
            ui.show_logo()
            name = input(f"{Fore.CYAN}Enter your name: {Style.RESET_ALL}").strip()
            
            if name:
                current_player = engine.register_player(name)
                ui.show_welcome(name)
                adventure_loop(engine, ui)
            
        elif choice == '2':  # Continue Journey
            if current_player:
                adventure_loop(engine, ui)
            else:
                name = input(f"{Fore.CYAN}Enter your name: {Style.RESET_ALL}").strip()
                if name:
                    current_player = engine.register_player(name)
                    ui.show_welcome(name)
                    adventure_loop(engine, ui)
           
            
        elif choice == '3':  # View Statistics
            if current_player:
                stats = engine.get_player_stats()
                ui.show_stats(stats)
            else:
                ui.show_error("Please start an adventure first!")
        
        elif choice == '4':  # Exit
            ui.show_goodbye()
            break
        
        else:
            ui.show_error("Invalid choice!")
    
    # Cleanup
    engine.close()

def adventure_loop(engine, ui):
    """Main adventure gameplay loop"""
    while True:
        # Get available stories
        stories = engine.get_available_stories()
        
        if not stories:
            ui.show_message("Loading more adventures...")
            return
        
        # Show story selection
        ui.show_era_menu(stories)
        choice = ui.get_input()
        
        if choice is None:
            return
        
        try:
            story_idx = int(choice)
            
            if story_idx == 0:
                return
            
            if 1 <= story_idx <= len(stories):
                selected_story = stories[story_idx - 1]
                
                # Select story
                engine.select_story(selected_story['id'])
                
                # Play story
                play_story_interactive(engine, ui, selected_story)
            else:
                ui.show_error("Invalid story selection!")
                
        except ValueError:
            ui.show_error("Please enter a number!")

def play_story_interactive(engine, ui, story):
    """Play through a story with player interaction"""
    # Show intro
    intro = engine.ai.generate_story_intro(story)
    ui.show_story_intro(intro)
    
    # Present choices
    for i in range(3):
        ui.clear_screen()
        context = f"{story['description']} - Part {i+1}"
        situation = f"You encounter a critical moment in the story..."
        
        choices = engine.ai.generate_choices(context, situation)
        ui.show_choice(situation, choices)
        
        choice = ui.get_input()
        
        if choice and choice.upper() in ['A', 'B', 'C']:
            engine.make_choice(choice.upper())
            
            # Show consequence
            consequence = engine.ai.generate_consequence(choice.upper(), story['description'])
            ui.show_consequence(consequence)
        else:
            # Default choice
            engine.make_choice('B')
            consequence = engine.ai.generate_consequence('B', story['description'])
            ui.show_consequence(consequence)
    
    # Complete story
    ui.clear_screen()
    result = engine.complete_story()
    
    if result:
        ui.show_story_conclusion(
            result['conclusion'],
            result['score'],
            result['wisdom_level'],
            result['faith_level']
        )
    
    input(f"\n{Fore.DIM}Press Enter to continue your journey...{Style.RESET_ALL}")

if __name__ == '__main__':
    from colorama import init, Fore, Style
    init(autoreset=True)
    
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Game interrupted. Thank you for playing!{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}An error occurred: {str(e)}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

