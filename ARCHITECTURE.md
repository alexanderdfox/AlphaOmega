# System Architecture

## High-Level Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      Superbook Adventure                    │
│                   Time Travel Bible Game                     │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      game.py (Entry Point)                  │
│  - Initializes game components                              │
│  - Manages main game loop                                   │
│  - Coordinates user interaction                             │
└─────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    ▼                   ▼
    ┌──────────────────────┐   ┌──────────────────────┐
    │   GameEngine         │   │   GameUI             │
    │  - Player management │   │  - Display handling  │
    │  - Story selection   │   │  - Menus & prompts   │
    │  - Progress tracking │   │  - Color formatting  │
    │  - Score calculation │   │  - ASCII art         │
    └──────────────────────┘   └──────────────────────┘
              │                          │
              │                          │
              ▼                          ▼
    ┌──────────────────────────────────────────────────┐
    │              AIStoryteller                       │
    │  - Story introduction generation                 │
    │  - Choice generation                             │
    │  - Consequence generation                        │
    │  - Conclusion generation                         │
    │  - OpenAI GPT integration                        │
    └──────────────────────────────────────────────────┘
              │
              ▼
    ┌──────────────────────────────────────────────────┐
    │            OpenAI API (GPT-4o-mini)              │
    │  - Dynamic story generation                      │
    │  - Context-aware responses                       │
    │  - Biblically appropriate content                │
    └──────────────────────────────────────────────────┘
              │
              ▼
    ┌──────────────────────────────────────────────────┐
    │              Database (SQLite)                   │
    │  - stories: Bible story metadata                 │
    │  - player_progress: Journey tracking             │
    │  - character_stats: Player achievements          │
    │  - Location: data/crawler_database.db            │
    └──────────────────────────────────────────────────┘
              │
              ▲
              │
    ┌──────────────────────────────────────────────────┐
    │            BibleLoader                           │
    │  - Populates database with 18+ stories           │
    │  - Organizes stories by era                      │
    │  - Sets up progression system                    │
    └──────────────────────────────────────────────────┘
```

## Component Details

### Core Modules

#### game.py
- **Role**: Application entry point and orchestrator
- **Responsibilities**:
  - Initialize game components
  - Manage main menu loop
  - Handle user navigation
  - Coordinate game flow

#### GameEngine (game_logic/game_engine.py)
- **Role**: Core game logic
- **Responsibilities**:
  - Player registration and management
  - Story selection and loading
  - Choice processing
  - Score calculation
  - Progress saving
  - Stat tracking

#### AIStoryteller (utils/ai_storyteller.py)
- **Role**: AI-powered content generation
- **Responsibilities**:
  - Generate story introductions
  - Create interactive choices
  - Produce consequences
  - Write conclusions
  - Provide biblical insights

#### Database (utils/database.py)
- **Role**: Data persistence
- **Responsibilities**:
  - Bible story storage
  - Progress tracking
  - Statistics management
  - Query handling

#### GameUI (ui/game_ui.py)
- **Role**: User interface
- **Responsibilities**:
  - Display menus and screens
  - Format text with colors
  - Handle user input
  - Show progress and stats

#### BibleLoader (game_logic/bible_loader.py)
- **Role**: Content initialization
- **Responsibilities**:
  - Load Bible stories into database
  - Organize stories by era
  - Set unlock progression
  - Provide metadata

## Data Flow

### Story Loading Flow
```
User runs game.py
    ↓
initialize_game()
    ↓
BibleLoader.load_all_stories()
    ↓
Database.add_bible_story() × 18
    ↓
Database ready
```

### Gameplay Flow
```
User selects story
    ↓
GameEngine.select_story()
    ↓
AIStoryteller.generate_story_intro()
    ↓
GameUI.show_story_intro()
    ↓
[Loop 3 times:]
    AIStoryteller.generate_choices()
    ↓
    GameUI.show_choice()
    ↓
    User selects choice
    ↓
    AIStoryteller.generate_consequence()
    ↓
    GameUI.show_consequence()
    ↓
GameEngine.calculate_score()
    ↓
AIStoryteller.generate_story_conclusion()
    ↓
GameUI.show_story_conclusion()
    ↓
Database.save_progress()
    ↓
Unlock next stories
```

### Database Schema

#### stories
```sql
- id: INTEGER PRIMARY KEY
- title: TEXT
- era: TEXT
- book: TEXT
- chapter_start: INTEGER
- chapter_end: INTEGER
- description: TEXT
- characters: TEXT
- key_verses: TEXT
- moral_lesson: TEXT
- game_hints: TEXT
- unlock_order: INTEGER
```

#### player_progress
```sql
- id: INTEGER PRIMARY KEY
- player_name: TEXT
- story_id: INTEGER (FK)
- completed: BOOLEAN
- choices_made: TEXT
- score: INTEGER
- wisdom_level: INTEGER
- faith_level: INTEGER
- visited_at: TIMESTAMP
```

#### character_stats
```sql
- id: INTEGER PRIMARY KEY
- player_name: TEXT UNIQUE
- total_verses_read: INTEGER
- stories_completed: INTEGER
- time_travel_count: INTEGER
- knowledge_points: INTEGER
- created_at: TIMESTAMP
```

## External Dependencies

### OpenAI API
- **Model**: GPT-4o-mini
- **Purpose**: Content generation
- **Cost**: Pay-per-use
- **Requirements**: API key in .env

### SQLite
- **Purpose**: Local data storage
- **Location**: data/crawler_database.db
- **Type**: Embedded database

### Colorama
- **Purpose**: Terminal colors
- **Platform**: Cross-platform
- **Usage**: UI formatting

## Design Patterns

### Repository Pattern
Database class encapsulates all data access

### Strategy Pattern
Different AI prompts for different content types

### Singleton-ish Pattern
GameEngine manages single player session

### Facade Pattern
GameUI simplifies complex display operations

## Security Considerations

### API Key Management
- Stored in .env file
- Never committed to version control
- Retrieved via python-dotenv

### Input Validation
- Choice validation (A, B, C)
- Story ID bounds checking
- Name sanitization

### Error Handling
- Graceful degradation if AI unavailable
- Database transaction rollback
- User-friendly error messages

## Performance

### Database
- Indexed on player_name and story_id
- SQLite file-based (fast for reads)
- Lazy initialization

### AI Calls
- Batched where possible
- Caching not implemented (future optimization)
- Temperature tuning for balance

### UI
- Minimal redraws
- Efficient colorama usage
- Screen clearing only when needed

## Scalability

### Adding Stories
Simply add to BibleLoader.load_all_stories()

### Adding Eras
Add era string to BibleLoader stories

### Multiplayer
Would require database refactoring for sessions

### Persistence
Currently all progress saved to single database

## Testing Strategy (Future)

### Unit Tests
- Database operations
- Score calculation
- Choice validation

### Integration Tests
- Full story flow
- Progress persistence
- AI generation

### User Testing
- Educational effectiveness
- Age appropriateness
- Engagement metrics

