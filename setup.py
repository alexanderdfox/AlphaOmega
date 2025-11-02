"""Setup script for Superbook Time Travel Adventure"""
#!/usr/bin/env python3

import os

def create_env_file():
    """Create .env file if it doesn't exist"""
    if not os.path.exists('.env'):
        api_key = input("Enter your OpenAI API key: ").strip()
        if api_key:
            with open('.env', 'w') as f:
                f.write(f"OPENAI_API_KEY={api_key}\n")
            print("\n✓ .env file created successfully!")
            return True
        else:
            print("\n✗ No API key provided. Please create .env manually.")
            return False
    else:
        print("✓ .env file already exists")
        return True

if __name__ == '__main__':
    print("Setting up Superbook Time Travel Adventure...\n")
    
    # Create .env file
    create_env_file()
    
    # Make game.py executable
    os.system('chmod +x game.py')
    
    print("\n✓ Setup complete!")
    print("\nTo play the game, run: python game.py")

