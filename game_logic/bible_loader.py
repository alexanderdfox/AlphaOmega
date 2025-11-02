"""Load Bible stories into the database"""
from utils.database import Database

class BibleLoader:
    def __init__(self):
        """Initialize Bible loader"""
        self.db = Database()
    
    def load_all_stories(self):
        """Load comprehensive Bible stories into database"""
        stories = [
            # Creation Era
            {
                'title': 'The Creation of the World',
                'era': 'Creation',
                'book': 'Genesis',
                'chapter_start': 1,
                'chapter_end': 2,
                'description': 'God creates the heavens, earth, and all living things in six days',
                'characters': 'God, Adam, Eve',
                'key_verses': 'Genesis 1:1, Genesis 1:27',
                'moral_lesson': 'God is the creator of all things, and humanity was made in His image',
                'game_hints': 'Pay attention to the order of creation and God\'s declaration that it was "good"',
                'unlock_order': 1
            },
            {
                'title': 'Adam and Eve in the Garden',
                'era': 'Creation',
                'book': 'Genesis',
                'chapter_start': 2,
                'chapter_end': 3,
                'description': 'God places Adam and Eve in Eden with one prohibition',
                'characters': 'God, Adam, Eve, serpent',
                'key_verses': 'Genesis 2:16-17, Genesis 3:6',
                'moral_lesson': 'Disobeying God has consequences, but He still shows mercy',
                'game_hints': 'Remember the command and watch for the subtle deception',
                'unlock_order': 2
            },
            {
                'title': 'Cain and Abel',
                'era': 'Creation',
                'book': 'Genesis',
                'chapter_start': 4,
                'chapter_end': 4,
                'description': 'The first murder occurs when Cain kills his brother Abel',
                'characters': 'Cain, Abel, God',
                'key_verses': 'Genesis 4:7, Genesis 4:10',
                'moral_lesson': 'Sin crouches at the door, but we must master it',
                'game_hints': 'Consider what made Cain\'s offering unacceptable',
                'unlock_order': 3
            },
            
            # Early History
            {
                'title': 'Noah and the Ark',
                'era': 'Early History',
                'book': 'Genesis',
                'chapter_start': 6,
                'chapter_end': 9,
                'description': 'God saves Noah and his family from the great flood',
                'characters': 'Noah, Mrs. Noah, Shem, Ham, Japheth, God',
                'key_verses': 'Genesis 6:9, Genesis 7:23',
                'moral_lesson': 'God keeps His promises and provides salvation for those who trust Him',
                'game_hints': 'Noah was righteous and walked with God',
                'unlock_order': 1
            },
            {
                'title': 'The Tower of Babel',
                'era': 'Early History',
                'book': 'Genesis',
                'chapter_start': 11,
                'chapter_end': 11,
                'description': 'Humanity builds a tower to reach heaven and God confuses their language',
                'characters': 'Builders, God',
                'key_verses': 'Genesis 11:4, Genesis 11:7',
                'moral_lesson': 'Pride leads to downfall; God\'s plans cannot be thwarted',
                'game_hints': 'Consider the motivation behind building the tower',
                'unlock_order': 2
            },
            {
                'title': 'God\'s Promise to Abram',
                'era': 'Early History',
                'book': 'Genesis',
                'chapter_start': 12,
                'chapter_end': 15,
                'description': 'God calls Abram and promises to make him a great nation',
                'characters': 'Abram, Sarai, Lot, God',
                'key_verses': 'Genesis 12:2-3, Genesis 15:5',
                'moral_lesson': 'God\'s promises require faith and obedience',
                'game_hints': 'Abram left everything he knew to follow God',
                'unlock_order': 3
            },
            
            # Exodus Era
            {
                'title': 'Moses and the Burning Bush',
                'era': 'Exodus',
                'book': 'Exodus',
                'chapter_start': 3,
                'chapter_end': 4,
                'description': 'God appears to Moses in a burning bush and calls him to lead Israel',
                'characters': 'Moses, God',
                'key_verses': 'Exodus 3:14, Exodus 4:10',
                'moral_lesson': 'God equips those He calls, even when they feel inadequate',
                'game_hints': 'Moses made excuses but God provided',
                'unlock_order': 1
            },
            {
                'title': 'The Ten Plagues',
                'era': 'Exodus',
                'book': 'Exodus',
                'chapter_start': 7,
                'chapter_end': 12,
                'description': 'God sends ten plagues to convince Pharaoh to free the Israelites',
                'characters': 'Moses, Aaron, Pharaoh, Israelites',
                'key_verses': 'Exodus 7:5, Exodus 12:12',
                'moral_lesson': 'God demonstrates His power and keeps His promises to deliver His people',
                'game_hints': 'Each plague targeted an Egyptian god',
                'unlock_order': 2
            },
            {
                'title': 'Crossing the Red Sea',
                'era': 'Exodus',
                'book': 'Exodus',
                'chapter_start': 14,
                'chapter_end': 15,
                'description': 'God parts the Red Sea so the Israelites can escape, then closes it on Pharaoh\'s army',
                'characters': 'Moses, Israelites, Egyptians',
                'key_verses': 'Exodus 14:21, Exodus 14:31',
                'moral_lesson': 'When God makes a way, even the impossible becomes possible',
                'game_hints': 'The Israelites crossed on dry ground',
                'unlock_order': 3
            },
            
            # Promised Land
            {
                'title': 'Joshua and the Battle of Jericho',
                'era': 'Promised Land',
                'book': 'Joshua',
                'chapter_start': 6,
                'chapter_end': 6,
                'description': 'God gives Jericho to Israel through an unusual battle plan',
                'characters': 'Joshua, Israelites, Rahab',
                'key_verses': 'Joshua 6:2, Joshua 6:20',
                'moral_lesson': 'Obedience to God\'s specific instructions brings victory',
                'game_hints': 'Follow God\'s instructions exactly',
                'unlock_order': 1
            },
            {
                'title': 'Samson\'s Strength',
                'era': 'Promised Land',
                'book': 'Judges',
                'chapter_start': 13,
                'chapter_end': 16,
                'description': 'Samson, judge of Israel, has incredible strength from God',
                'characters': 'Samson, Delilah, Philistines',
                'key_verses': 'Judges 16:17, Judges 16:28',
                'moral_lesson': 'God\'s gifts are to be used for His glory, not our pride',
                'game_hints': 'Samson\'s strength came from his Nazirite vow',
                'unlock_order': 2
            },
            {
                'title': 'Ruth and Naomi',
                'era': 'Promised Land',
                'book': 'Ruth',
                'chapter_start': 1,
                'chapter_end': 4,
                'description': 'Ruth chooses to follow God and care for her mother-in-law',
                'characters': 'Ruth, Naomi, Boaz',
                'key_verses': 'Ruth 1:16-17, Ruth 2:12',
                'moral_lesson': 'Faithfulness and loyalty are rewarded by God',
                'game_hints': 'Ruth made a commitment despite hardship',
                'unlock_order': 3
            },
            
            # United Kingdom
            {
                'title': 'David and Goliath',
                'era': 'United Kingdom',
                'book': '1 Samuel',
                'chapter_start': 17,
                'chapter_end': 17,
                'description': 'Young David defeats the giant Goliath with God\'s help',
                'characters': 'David, Goliath, Saul, Israelites',
                'key_verses': '1 Samuel 17:45-46, 1 Samuel 17:50',
                'moral_lesson': 'With God, size doesn\'t matter; faith conquers giants',
                'game_hints': 'David\'s confidence came from God, not his own ability',
                'unlock_order': 1
            },
            {
                'title': 'Solomon\'s Wisdom',
                'era': 'United Kingdom',
                'book': '1 Kings',
                'chapter_start': 3,
                'chapter_end': 3,
                'description': 'God grants Solomon incredible wisdom to judge wisely',
                'characters': 'Solomon, God, two women',
                'key_verses': '1 Kings 3:9, 1 Kings 3:28',
                'moral_lesson': 'Seeking wisdom from God is better than seeking wealth or power',
                'game_hints': 'Solomon asked for wisdom to lead God\'s people',
                'unlock_order': 2
            },
            
            # Gospels
            {
                'title': 'The Birth of Jesus',
                'era': 'Gospels',
                'book': 'Luke',
                'chapter_start': 2,
                'chapter_end': 2,
                'description': 'Jesus is born in Bethlehem as the promised Messiah',
                'characters': 'Jesus, Mary, Joseph, shepherds, angels',
                'key_verses': 'Luke 2:11, Luke 2:14',
                'moral_lesson': 'God\'s greatest gift came in the humblest form',
                'game_hints': 'The Savior was born in a manger',
                'unlock_order': 1
            },
            {
                'title': 'Jesus Walks on Water',
                'era': 'Gospels',
                'book': 'Matthew',
                'chapter_start': 14,
                'chapter_end': 14,
                'description': 'Jesus demonstrates His power over nature by walking on water',
                'characters': 'Jesus, Peter, disciples',
                'key_verses': 'Matthew 14:27, Matthew 14:29',
                'moral_lesson': 'With faith in Jesus, we can do the impossible',
                'game_hints': 'Peter walked when he kept his eyes on Jesus',
                'unlock_order': 2
            },
            {
                'title': 'The Good Samaritan',
                'era': 'Gospels',
                'book': 'Luke',
                'chapter_start': 10,
                'chapter_end': 10,
                'description': 'Jesus tells a parable about showing love to those in need',
                'characters': 'Jesus, Samaritan, injured man',
                'key_verses': 'Luke 10:33-34, Luke 10:37',
                'moral_lesson': 'Love your neighbor as yourself, regardless of differences',
                'game_hints': 'The unexpected person was the true neighbor',
                'unlock_order': 3
            },
            {
                'title': 'The Resurrection',
                'era': 'Gospels',
                'book': 'John',
                'chapter_start': 20,
                'chapter_end': 20,
                'description': 'Jesus rises from the dead, defeating sin and death',
                'characters': 'Jesus, Mary Magdalene, disciples',
                'key_verses': 'John 20:18, John 20:29',
                'moral_lesson': 'Jesus conquered death and offers eternal life to all who believe',
                'game_hints': 'The empty tomb changed everything',
                'unlock_order': 4
            },
            
            # Early Church
            {
                'title': 'The Day of Pentecost',
                'era': 'Early Church',
                'book': 'Acts',
                'chapter_start': 2,
                'chapter_end': 2,
                'description': 'The Holy Spirit fills the believers on Pentecost',
                'characters': 'Disciples, Holy Spirit, believers',
                'key_verses': 'Acts 2:3-4, Acts 2:41',
                'moral_lesson': 'The Holy Spirit empowers believers to share the Gospel',
                'game_hints': 'The Spirit came with power and fire',
                'unlock_order': 1
            },
            {
                'title': 'Paul\'s Conversion',
                'era': 'Early Church',
                'book': 'Acts',
                'chapter_start': 9,
                'chapter_end': 9,
                'description': 'Saul meets Jesus on the road to Damascus and is transformed',
                'characters': 'Saul/Paul, Jesus, Ananias',
                'key_verses': 'Acts 9:3-4, Acts 9:15',
                'moral_lesson': 'God can transform anyone, even our greatest enemies',
                'game_hints': 'The persecutor became the persecuted',
                'unlock_order': 2
            },
        ]
        
        # Load stories into database
        for story in stories:
            self.db.add_bible_story(**story)
        
        print(f"Loaded {len(stories)} Bible stories into database")
    
    def close(self):
        """Close database"""
        self.db.close()

