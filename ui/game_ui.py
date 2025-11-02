"""User interface for the Superbook Time Travel Adventure"""
from colorama import init, Fore, Style
import os
import sys

init(autoreset=True)

class GameUI:
    def __init__(self):
        """Initialize game UI"""
        self.clear_screen()
    
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_logo(self):
        """Display game logo"""
        logo = f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║        {Fore.YELLOW}✨ SUPERBOOK TIME TRAVEL ADVENTURE ✨{Fore.CYAN}            ║
║                                                              ║
║              {Fore.WHITE}Journey Through Biblical History{Fore.CYAN}              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
        print(logo)
    
    def show_main_menu(self):
        """Display main menu"""
        menu = f"""
{Fore.GREEN}╔════════════════════════════════════════════════════════╗{Fore.WHITE}
║                  {Fore.YELLOW}MAIN MENU{Fore.WHITE}                        ║
╚════════════════════════════════════════════════════════════╝

{Fore.CYAN}1.{Fore.WHITE} Start New Adventure
{Fore.CYAN}2.{Fore.WHITE} Continue Your Journey
{Fore.CYAN}3.{Fore.WHITE} View Your Statistics
{Fore.CYAN}4.{Fore.WHITE} Exit Game

{Fore.YELLOW}Enter your choice: {Style.RESET_ALL}"""
        print(menu)
    
    def show_welcome(self, player_name):
        """Display welcome message"""
        welcome = f"""
{Fore.GREEN}╔════════════════════════════════════════════════════════╗{Fore.WHITE}
║                                                          ║
║  {Fore.YELLOW}Welcome, {Fore.CYAN}{player_name}{Fore.YELLOW}!{Fore.WHITE}                              ║
║                                                          ║
║  {Fore.WHITE}Superbook is ready to transport you through time...   ║
║                                                          ║
╚════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
        print(welcome)
    
    def show_era_menu(self, available_stories):
        """Display available stories grouped by era"""
        print(f"\n{Fore.GREEN}╔════════════════════════════════════════════════════════╗")
        print(f"{Fore.WHITE}║         {Fore.YELLOW}CHOOSE YOUR TIME TRAVEL DESTINATION{Fore.WHITE}          ║")
        print(f"{Fore.GREEN}╚════════════════════════════════════════════════════════╝\n")
        
        current_era = None
        option_num = 1
        
        for story in available_stories:
            if story['era'] != current_era:
                current_era = story['era']
                print(f"\n{Fore.MAGENTA}📜 {current_era} 📜{Style.RESET_ALL}")
            
            print(f"{Fore.CYAN}{option_num}.{Fore.WHITE} {story['title']}")
            print(f"   {Fore.DIM}{story['book']} {story['chapter_start']}-{story['chapter_end']}{Style.RESET_ALL}")
            option_num += 1
        
        print(f"\n{Fore.YELLOW}Select a story (or 0 to return): {Style.RESET_ALL}")
    
    def show_story_intro(self, intro_text):
        """Display story introduction"""
        self.clear_screen()
        print(f"\n{Fore.GREEN}{'='*60}")
        print(f"{Fore.YELLOW}THE ADVENTURE BEGINS...{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{'='*60}{Style.RESET_ALL}\n")
        print(intro_text)
        input(f"\n{Fore.DIM}Press Enter to continue...{Style.RESET_ALL}")
    
    def show_choice(self, situation, choices_text):
        """Display a choice situation"""
        print(f"\n{Fore.YELLOW}{'='*60}")
        print(f"{Fore.WHITE}{situation}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'='*60}{Style.RESET_ALL}\n")
        print(choices_text)
        print()
    
    def show_consequence(self, consequence_text):
        """Display consequence of a choice"""
        print(f"\n{Fore.CYAN}💫 What happens next...{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{consequence_text}{Style.RESET_ALL}\n")
        input(f"{Fore.DIM}Press Enter to continue...{Style.RESET_ALL}")
    
    def show_story_conclusion(self, conclusion, score, wisdom, faith):
        """Display story conclusion"""
        print(f"\n{Fore.GREEN}{'='*60}")
        print(f"{Fore.YELLOW}ADVENTURE COMPLETE!{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{'='*60}{Style.RESET_ALL}\n")
        print(conclusion)
        
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}YOUR RESULTS:{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Score: {Fore.GREEN}{score}/100{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Wisdom Level: {Fore.BLUE}{wisdom}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Faith Level: {Fore.MAGENTA}{faith}{Style.RESET_ALL}")
        print()
    
    def show_stats(self, stats):
        """Display player statistics"""
        self.clear_screen()
        print(f"\n{Fore.GREEN}{'='*60}")
        print(f"{Fore.YELLOW}YOUR JOURNEY STATISTICS{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{'='*60}{Style.RESET_ALL}\n")
        
        if stats:
            print(f"{Fore.WHITE}Stories Completed: {Fore.CYAN}{stats.get('stories_completed', 0)}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}Time Travels: {Fore.CYAN}{stats.get('time_travel_count', 0)}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}Knowledge Points: {Fore.CYAN}{stats.get('knowledge_points', 0)}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}Verses Read: {Fore.CYAN}{stats.get('total_verses_read', 0)}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}No statistics available yet!{Style.RESET_ALL}")
        
        print(f"\n{Fore.GREEN}{'='*60}\n")
        input(f"{Fore.DIM}Press Enter to return to menu...{Style.RESET_ALL}")
    
    def get_input(self):
        """Get user input"""
        try:
            return input().strip()
        except (EOFError, KeyboardInterrupt):
            return None
    
    def show_error(self, message):
        """Display error message"""
        print(f"\n{Fore.RED}❌ Error: {message}{Style.RESET_ALL}\n")
        input(f"{Fore.DIM}Press Enter to continue...{Style.RESET_ALL}")
    
    def show_message(self, message):
        """Display a general message"""
        print(f"\n{Fore.GREEN}{message}{Style.RESET_ALL}\n")
    
    def show_goodbye(self):
        """Display farewell message"""
        goodbye = f"""
{Fore.CYAN}
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║     {Fore.YELLOW}Thank you for playing Superbook Adventure!{Fore.CYAN}         ║
║                                                              ║
║           {Fore.WHITE}May God bless your journey!{Fore.CYAN}                  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
        print(goodbye)

