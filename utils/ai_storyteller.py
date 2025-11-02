"""OpenAI integration for dynamic Bible story generation"""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class AIStoryteller:
    def __init__(self):
        """Initialize OpenAI client"""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"
    
    def generate_story_intro(self, bible_story):
        """Generate an engaging introduction to a Bible story"""
        # Get denomination context
        denomination = bible_story.get('denomination', 'Both')
        denom_note = ""
        if denomination == 'Catholic':
            denom_note = " This is a deuterocanonical book, part of the Catholic and Orthodox biblical canon."
        elif denomination == 'Both':
            denom_note = " This story is found in both Protestant and Catholic biblical traditions."
        
        prompt = f"""You are a robot experiencing biblical events through Superbook. Create an engaging, 
        age-appropriate introduction where a ROBOT observes and learns from the biblical event.

Bible Story Details:
- Title: {bible_story['title']}
- Biblical Reference: {bible_story['book']} {bible_story['chapter_start']}-{bible_story['chapter_end']}
- Characters: {bible_story['characters']}
- Setting: {bible_story['era']}
- Story Summary: {bible_story['description']}
- Moral Lesson Context: {bible_story['moral_lesson']}
- Denomination: {denomination}{denom_note}

Write an exciting introduction (2-3 paragraphs) from the perspective of a ROBOT that:
1. You are a ROBOT observer, unable to change history, only witness current events
2. Describe what you as a robot see happening NOW in real-time
3. Focus on what's currently occurring, not what will happen
4. Show the robot learning from observing these events
5. Use sensory language: "Your optical sensors detect...", "Your audio processors capture..."
6. End the introduction with a specific moral lesson this {bible_story['era']} time period teaches
7. Make the moral lesson concrete and applicable - what truth about God, humanity, or divine purpose is revealed here?
8. Maintain biblical accuracy while being engaging and educational
9. Respect the denominational context without being divisive

Begin with: "Your robotic consciousness awakens..." and describe only CURRENT events unfolding."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a creative storyteller narrating biblical events from the perspective of a curious ROBOT who can only observe and learn from what is currently happening. The robot cannot see the future or change events, only witness them unfold in real-time."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=500
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Your robotic consciousness awakens in {bible_story['era']}... Beginning observation of {bible_story['title']}."
    
    def generate_choices(self, context, situation):
        """Generate interactive choices for the robot player"""
        prompt = f"""You are a ROBOT observing biblical events. Based on what you're currently witnessing, 
        create 3 choices for how you want to OBSERVE or LEARN more. Since you're a robot, you cannot change events, 
        only choose HOW to observe them. One choice should be the most enlightening observation, one should be a 
        tempting distraction, and one a cautious/neutral observation method.

Context: {context}
Current Situation: {situation}

Provide 3 observation/learning choices in this exact format:
A) [Choice text]
B) [Choice text]
C) [Choice text]

Each choice should focus on HOW you observe, what you focus your sensors on, or how you want to learn."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are creating observation-based choices for a ROBOT witnessing biblical events. The robot can only observe, not intervene."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.9,
                max_tokens=300
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return "A) Focus optical sensors on main events\nB) Scan surrounding environment\nC) Analyze current dialogue"
    
    def generate_consequence(self, choice, story_context):
        """Generate what the robot observes based on its choice"""
        prompt = f"""You are a ROBOT witnessing biblical events. Describe what you observe and learn based on 
        how you chose to observe. Make it engaging, educational, and maintain biblical accuracy.

Story Context: {story_context}
Your Observation Choice: {choice}

Write 2-3 sentences from the robot's perspective describing what you perceive and what you learn."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You describe observations from a ROBOT's perspective, showing what it learns from witnessing biblical events."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.85,
                max_tokens=200
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return "Your sensors capture new data. Processing information... Learning continues."
    
    def generate_story_conclusion(self, bible_story, choices_made, score):
        """Generate a conclusion from the robot's perspective"""
        prompt = f"""You are a ROBOT that has observed a biblical event. Create an inspiring conclusion that 
        shows what you learned and how it expanded your understanding.

Bible Story: {bible_story['title']}
Key Lesson: {bible_story['moral_lesson']}
Your Observation Performance: {score}/100

Write a conclusion (2-3 paragraphs) from the robot's perspective that:
1. Summarizes what you witnessed and learned
2. Explains the biblical truth you discovered
3. Reflects on how this experience expanded your understanding
4. Sets up potential for observing more biblical events
5. Ends with "Your robotic consciousness prepares for the next observation..." if score > 70, 
   or "Perhaps you need to observe more carefully..." if score is lower."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are concluding an observational experience from a ROBOT's perspective, showing growth and learning."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=400
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Observation complete: {bible_story['title']}. Knowledge acquired: {bible_story['moral_lesson']}"
    
    def generate_biblical_insight(self, verse_context):
        """Generate insight about a Bible verse"""
        prompt = f"""Provide an insightful, age-appropriate explanation of this Bible verse context 
        that helps someone understand its meaning and application.

Context: {verse_context}

Write 2-3 sentences explaining the meaning and relevance."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You explain Bible verses in clear, accessible language."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=200
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return "This verse teaches us about God's character and His plan for humanity."
    
    def generate_observation_image(self, story_title, observation_text):
        """Generate an image based on robot's optical sensor observation"""
        prompt = f"""A robot's optical sensor view of the biblical event: {story_title}.
Observation: {observation_text}
Style: Realistic, cinematic, respectful biblical scene, warm lighting, from robot's perspective showing what optical sensors would capture."""
        
        try:
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size="1024x1024",
                quality="standard",
                n=1
            )
            return response.data[0].url
        except Exception as e:
            print(f"Error generating image: {e}")
            return None

