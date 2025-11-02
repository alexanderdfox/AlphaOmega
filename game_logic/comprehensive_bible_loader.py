"""Comprehensive Bible story loader for Protestant and Catholic faiths"""
from utils.database import Database

class ComprehensiveBibleLoader:
    def __init__(self):
        """Initialize comprehensive Bible loader"""
        self.db = Database()
    
    def load_all_stories(self):
        """Load comprehensive Bible stories for both Protestant and Catholic"""
        
        # Get complete Old Testament books (both denominations)
        old_testament_books = [
            'Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy',
            'Joshua', 'Judges', 'Ruth', '1 Samuel', '2 Samuel',
            '1 Kings', '2 Kings', '1 Chronicles', '2 Chronicles', 'Ezra',
            'Nehemiah', 'Tobit', 'Judith', 'Esther', '1 Maccabees',
            '2 Maccabees', 'Job', 'Psalms', 'Proverbs', 'Ecclesiastes',
            'Song of Songs', 'Wisdom of Solomon', 'Sirach', 'Isaiah',
            'Jeremiah', 'Lamentations', 'Baruch', 'Ezekiel', 'Daniel',
            'Hosea', 'Joel', 'Amos', 'Obadiah', 'Jonah',
            'Micah', 'Nahum', 'Habakkuk', 'Zephaniah', 'Haggai',
            'Zechariah', 'Malachi'
        ]
        
        # Get complete New Testament books
        new_testament_books = [
            'Matthew', 'Mark', 'Luke', 'John', 'Acts',
            'Romans', '1 Corinthians', '2 Corinthians', 'Galatians', 'Ephesians',
            'Philippians', 'Colossians', '1 Thessalonians', '2 Thessalonians',
            '1 Timothy', '2 Timothy', 'Titus', 'Philemon', 'Hebrews',
            'James', '1 Peter', '2 Peter', '1 John', '2 John',
            '3 John', 'Jude', 'Revelation'
        ]
        
        # Catholic-only books (apocryphal/deuterocanonical)
        catholic_only = ['Tobit', 'Judith', '1 Maccabees', '2 Maccabees', 
                         'Wisdom of Solomon', 'Sirach', 'Baruch']
        
        stories = []
        story_id = 1
        
        # Generate stories for Old Testament
        for book in old_testament_books:
            chapters = self._get_book_chapters(book)
            denomination = 'Catholic' if book in catholic_only else 'Both'
            
            for chapter in range(1, chapters + 1):
                story = self._create_story_from_book_chapter(
                    book, chapter, story_id, 'Old Testament', denomination
                )
                stories.append(story)
                story_id += 1
        
        # Generate stories for New Testament
        for book in new_testament_books:
            chapters = self._get_book_chapters(book)
            denomination = 'Both'  # All NT books are in both
            
            for chapter in range(1, chapters + 1):
                story = self._create_story_from_book_chapter(
                    book, chapter, story_id, 'New Testament', denomination
                )
                stories.append(story)
                story_id += 1
        
        # Load all stories into database
        for story in stories:
            self.db.add_bible_story(**story)
        
        print(f"Loaded {len(stories)} Bible stories into database")
        print(f"Protestant: {sum(1 for s in stories if s['denomination'] in ['Both', 'Protestant'])} stories")
        print(f"Catholic: {len(stories)} stories")
    
    def _get_book_chapters(self, book):
        """Get number of chapters for a book"""
        chapter_counts = {
            # Old Testament
            'Genesis': 50, 'Exodus': 40, 'Leviticus': 27, 'Numbers': 36, 'Deuteronomy': 34,
            'Joshua': 24, 'Judges': 21, 'Ruth': 4, '1 Samuel': 31, '2 Samuel': 24,
            '1 Kings': 22, '2 Kings': 25, '1 Chronicles': 29, '2 Chronicles': 36, 'Ezra': 10,
            'Nehemiah': 13, 'Tobit': 14, 'Judith': 16, 'Esther': 10, '1 Maccabees': 16,
            '2 Maccabees': 15, 'Job': 42, 'Psalms': 150, 'Proverbs': 31, 'Ecclesiastes': 12,
            'Song of Songs': 8, 'Wisdom of Solomon': 19, 'Sirach': 51, 'Isaiah': 66,
            'Jeremiah': 52, 'Lamentations': 5, 'Baruch': 5, 'Ezekiel': 48, 'Daniel': 14,
            'Hosea': 14, 'Joel': 3, 'Amos': 9, 'Obadiah': 1, 'Jonah': 4,
            'Micah': 7, 'Nahum': 3, 'Habakkuk': 3, 'Zephaniah': 3, 'Haggai': 2,
            'Zechariah': 14, 'Malachi': 4,
            # New Testament
            'Matthew': 28, 'Mark': 16, 'Luke': 24, 'John': 21, 'Acts': 28,
            'Romans': 16, '1 Corinthians': 16, '2 Corinthians': 13, 'Galatians': 6, 'Ephesians': 6,
            'Philippians': 4, 'Colossians': 4, '1 Thessalonians': 5, '2 Thessalonians': 3,
            '1 Timothy': 6, '2 Timothy': 4, 'Titus': 3, 'Philemon': 1, 'Hebrews': 13,
            'James': 5, '1 Peter': 5, '2 Peter': 3, '1 John': 5, '2 John': 1,
            '3 John': 1, 'Jude': 1, 'Revelation': 22
        }
        return chapter_counts.get(book, 1)
    
    def _create_story_from_book_chapter(self, book, chapter, story_id, era, denomination):
        """Create a story entry for a book chapter"""
        # Map books to their time periods/eras for better moral lessons
        era_mapping = self._get_era_mapping()
        detailed_era = era_mapping.get(book, era)
        
        return {
            'title': f'{book} Chapter {chapter}',
            'era': detailed_era,
            'book': book,
            'chapter_start': chapter,
            'chapter_end': chapter,
            'description': f'A complete story from {book} chapter {chapter}, providing biblical context and narrative',
            'characters': 'Various biblical characters',
            'key_verses': f'{book} {chapter}:1',
            'moral_lesson': f'A {detailed_era} lesson: Observing this event reveals truths about God\'s nature, human nature, and divine purpose',
            'game_hints': f'Read {book} chapter {chapter} for context',
            'unlock_order': story_id,
            'denomination': denomination
        }
    
    def _get_era_mapping(self):
        """Map books to their specific biblical eras for contextual moral lessons"""
        return {
            # Old Testament
            'Genesis': 'Creation Era',
            'Exodus': 'Exodus Era',
            'Leviticus': 'Exodus Era',
            'Numbers': 'Exodus Era',
            'Deuteronomy': 'Promised Land',
            'Joshua': 'Promised Land',
            'Judges': 'Promised Land',
            'Ruth': 'Promised Land',
            '1 Samuel': 'United Kingdom',
            '2 Samuel': 'United Kingdom',
            '1 Kings': 'United Kingdom',
            '2 Kings': 'United Kingdom',
            '1 Chronicles': 'United Kingdom',
            '2 Chronicles': 'United Kingdom',
            'Ezra': 'Exile & Return',
            'Nehemiah': 'Exile & Return',
            'Esther': 'Exile & Return',
            'Job': 'Wisdom Literature',
            'Psalms': 'Wisdom Literature',
            'Proverbs': 'Wisdom Literature',
            'Ecclesiastes': 'Wisdom Literature',
            'Song of Songs': 'Wisdom Literature',
            'Isaiah': 'Prophetic Era',
            'Jeremiah': 'Prophetic Era',
            'Lamentations': 'Prophetic Era',
            'Ezekiel': 'Prophetic Era',
            'Daniel': 'Prophetic Era',
            'Hosea': 'Prophetic Era',
            'Joel': 'Prophetic Era',
            'Amos': 'Prophetic Era',
            'Obadiah': 'Prophetic Era',
            'Jonah': 'Prophetic Era',
            'Micah': 'Prophetic Era',
            'Nahum': 'Prophetic Era',
            'Habakkuk': 'Prophetic Era',
            'Zephaniah': 'Prophetic Era',
            'Haggai': 'Prophetic Era',
            'Zechariah': 'Prophetic Era',
            'Malachi': 'Prophetic Era',
            # Catholic Deuterocanonical
            'Tobit': 'Wisdom Literature',
            'Judith': 'Exile & Return',
            'Wisdom of Solomon': 'Wisdom Literature',
            'Sirach': 'Wisdom Literature',
            'Baruch': 'Prophetic Era',
            '1 Maccabees': 'Exile & Return',
            '2 Maccabees': 'Exile & Return',
            # New Testament
            'Matthew': 'Gospels',
            'Mark': 'Gospels',
            'Luke': 'Gospels',
            'John': 'Gospels',
            'Acts': 'Early Church',
            'Romans': 'Early Church',
            '1 Corinthians': 'Early Church',
            '2 Corinthians': 'Early Church',
            'Galatians': 'Early Church',
            'Ephesians': 'Early Church',
            'Philippians': 'Early Church',
            'Colossians': 'Early Church',
            '1 Thessalonians': 'Early Church',
            '2 Thessalonians': 'Early Church',
            '1 Timothy': 'Early Church',
            '2 Timothy': 'Early Church',
            'Titus': 'Early Church',
            'Philemon': 'Early Church',
            'Hebrews': 'Early Church',
            'James': 'Early Church',
            '1 Peter': 'Early Church',
            '2 Peter': 'Early Church',
            '1 John': 'Early Church',
            '2 John': 'Early Church',
            '3 John': 'Early Church',
            'Jude': 'Early Church',
            'Revelation': 'Prophetic Era'
        }
    
    def close(self):
        """Close database"""
        self.db.close()

