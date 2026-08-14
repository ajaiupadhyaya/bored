import os
import json
import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
import openai
from twilio.rest import Client
import sqlite3
import random

@dataclass
class HouseMood:
    timestamp: str
    person: str
    mood: str
    message: str
    confidence: float

@dataclass
class HouseVibe:
    overall_mood: str
    dominant_emotion: str
    funny_interpretation: str
    tiktok_idea: str
    house_personality: str
    timestamp: str

class HouseMoodRing:
    def __init__(self):
        self.db_path = "house_moods.db"
        self.init_database()
        
        # Initialize AI (you'll need to add your API keys)
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key and api_key != "your_openai_api_key_here":
            self.openai_client = openai.OpenAI(api_key=api_key)
        else:
            self.openai_client = None
        
        # Initialize Twilio for SMS (optional)
        twilio_sid = os.getenv("TWILIO_ACCOUNT_SID")
        twilio_token = os.getenv("TWILIO_AUTH_TOKEN")
        if twilio_sid and twilio_token and twilio_sid != "your_twilio_account_sid_here":
            self.twilio_client = Client(twilio_sid, twilio_token)
        else:
            self.twilio_client = None
        
        self.house_members = [
            "Alex", "Sarah", "Mike", "Emma", "Jake", "Luna", "Chris", "Zoe"
        ]
        
        self.mood_keywords = {
            "happy": ["happy", "great", "awesome", "amazing", "love", "excited", "yay", "😊", "🎉"],
            "sad": ["sad", "down", "depressed", "crying", "😢", "💔", "worried"],
            "angry": ["angry", "mad", "furious", "annoyed", "😠", "🔥", "pissed"],
            "stressed": ["stressed", "overwhelmed", "busy", "deadline", "😰", "💀"],
            "chill": ["chill", "relaxed", "calm", "peaceful", "😌", "zen", "cozy"],
            "chaotic": ["chaos", "crazy", "wild", "insane", "🤪", "🔥", "unhinged"],
            "hungry": ["hungry", "food", "eat", "snack", "🍕", "🍔", "starving"],
            "tired": ["tired", "sleepy", "exhausted", "😴", "zzz", "bed"]
        }
    
    def init_database(self):
        """Initialize SQLite database for storing moods"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS moods (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                person TEXT,
                mood TEXT,
                message TEXT,
                confidence REAL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS house_vibes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                overall_mood TEXT,
                dominant_emotion TEXT,
                funny_interpretation TEXT,
                tiktok_idea TEXT,
                house_personality TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def analyze_mood(self, message: str, person: str) -> HouseMood:
        """Analyze a message and determine the mood"""
        message_lower = message.lower()
        detected_moods = []
        
        for mood, keywords in self.mood_keywords.items():
            for keyword in keywords:
                if keyword in message_lower:
                    detected_moods.append(mood)
        
        # If no mood detected, use AI to analyze
        if not detected_moods:
            mood = self.ai_mood_analysis(message)
            confidence = 0.7
        else:
            # Use the most common mood detected
            mood = max(set(detected_moods), key=detected_moods.count)
            confidence = len(detected_moods) / len(self.mood_keywords)
        
        return HouseMood(
            timestamp=datetime.datetime.now().isoformat(),
            person=person,
            mood=mood,
            message=message,
            confidence=confidence
        )
    
    def ai_mood_analysis(self, message: str) -> str:
        """Use AI to analyze mood if keywords don't match"""
        if self.openai_client is None:
            return "chill"  # Default fallback when no API key
        
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Analyze the mood of this message and respond with just one word: happy, sad, angry, stressed, chill, chaotic, hungry, or tired."},
                    {"role": "user", "content": message}
                ],
                max_tokens=10
            )
            return response.choices[0].message.content.strip().lower()
        except:
            return "chill"  # Default fallback
    
    def generate_house_vibe(self) -> HouseVibe:
        """Generate overall house mood and funny interpretation"""
        recent_moods = self.get_recent_moods(hours=24)
        
        if not recent_moods:
            return self.default_house_vibe()
        
        # Analyze collective mood
        mood_counts = {}
        for mood in recent_moods:
            mood_counts[mood.mood] = mood_counts.get(mood.mood, 0) + 1
        
        dominant_mood = max(mood_counts, key=mood_counts.get)
        overall_mood = self.determine_overall_mood(mood_counts)
        
        # Generate funny interpretation
        funny_interpretation = self.generate_funny_interpretation(overall_mood, dominant_mood, recent_moods)
        tiktok_idea = self.generate_tiktok_idea(overall_mood, recent_moods)
        house_personality = self.generate_house_personality(overall_mood, recent_moods)
        
        return HouseVibe(
            overall_mood=overall_mood,
            dominant_emotion=dominant_mood,
            funny_interpretation=funny_interpretation,
            tiktok_idea=tiktok_idea,
            house_personality=house_personality,
            timestamp=datetime.datetime.now().isoformat()
        )
    
    def generate_funny_interpretation(self, overall_mood: str, dominant_mood: str, recent_moods: List[HouseMood]) -> str:
        """Generate hilarious interpretation of house mood"""
        interpretations = {
            "chaotic": [
                "The house is currently operating at maximum chaos levels. It's like a sitcom where everyone forgot they're not actually characters in a TV show.",
                "Your house has achieved peak unhinged energy. It's giving 'college dorm meets reality TV show' vibes.",
                "The collective brain cell count is at an all-time low, but the entertainment value is through the roof!",
                "It's like watching a group of adults try to adult, but failing spectacularly in the most endearing way possible."
            ],
            "chill": [
                "The house has achieved zen master status. Everyone is just vibing like they're in a meditation retreat.",
                "Your house is currently operating at maximum chill levels. It's like a spa, but with more snacks and less judgment.",
                "The collective energy is so peaceful, even the houseplants are probably meditating.",
                "Everyone is just existing in perfect harmony, like a well-oiled machine that runs on good vibes and takeout."
            ],
            "stressed": [
                "The house is currently operating at maximum stress levels. It's like a pressure cooker, but with more deadlines and less actual cooking.",
                "Your house has achieved peak adulting energy. Everyone is stressed, but at least you're stressed together!",
                "The collective anxiety is so high, even the coffee is probably stressed about being consumed.",
                "It's like watching a group of people try to juggle life, but they're all juggling different things and occasionally dropping them."
            ],
            "happy": [
                "The house is currently operating at maximum joy levels. It's like a happiness factory, but with more laughter and less actual production.",
                "Your house has achieved peak good vibes energy. Everyone is just radiating positivity like human sunbeams.",
                "The collective happiness is so high, even the house itself is probably smiling.",
                "It's like watching a group of people who actually enjoy each other's company. Revolutionary concept!"
            ]
        }
        
        return random.choice(interpretations.get(overall_mood, interpretations["chill"]))
    
    def generate_tiktok_idea(self, overall_mood: str, recent_moods: List[HouseMood]) -> str:
        """Generate TikTok content ideas based on house mood"""
        ideas = {
            "chaotic": [
                "POV: You live in a house where everyone is just vibing in their own little world of chaos",
                "Day in the life of a house that's basically a sitcom waiting to happen",
                "House tour: The chaos edition (featuring mystery smells and questionable life choices)",
                "Rating our house's chaos level from 1-10 (spoiler: it's off the charts)"
            ],
            "chill": [
                "POV: You live in a house where everyone is just peacefully existing",
                "Day in the life of a house that's basically a meditation retreat",
                "House tour: The zen edition (featuring good vibes and zero drama)",
                "Rating our house's chill level from 1-10 (spoiler: it's maximum)"
            ],
            "stressed": [
                "POV: You live in a house where everyone is just trying to adult",
                "Day in the life of a house that's basically a pressure cooker",
                "House tour: The stressed edition (featuring deadlines and existential dread)",
                "Rating our house's stress level from 1-10 (spoiler: it's concerning)"
            ],
            "happy": [
                "POV: You live in a house where everyone is just radiating good energy",
                "Day in the life of a house that's basically a happiness factory",
                "House tour: The joy edition (featuring laughter and good vibes)",
                "Rating our house's happiness level from 1-10 (spoiler: it's off the charts)"
            ]
        }
        
        return random.choice(ideas.get(overall_mood, ideas["chill"]))
    
    def generate_house_personality(self, overall_mood: str, recent_moods: List[HouseMood]) -> str:
        """Generate house personality based on collective mood"""
        personalities = {
            "chaotic": "The House of Beautiful Chaos - where plans go to die and memories are made",
            "chill": "The House of Eternal Zen - where stress goes to die and peace is made",
            "stressed": "The House of Maximum Adulting - where deadlines live and sleep goes to die",
            "happy": "The House of Infinite Joy - where happiness lives and sadness goes to die"
        }
        
        return personalities.get(overall_mood, "The House of Mystery - where anything can happen")
    
    def determine_overall_mood(self, mood_counts: Dict[str, int]) -> str:
        """Determine overall house mood from individual moods"""
        total_moods = sum(mood_counts.values())
        
        # Calculate percentages
        mood_percentages = {mood: count/total_moods for mood, count in mood_counts.items()}
        
        # Determine overall mood based on dominant emotions
        if mood_percentages.get("chaotic", 0) > 0.3:
            return "chaotic"
        elif mood_percentages.get("stressed", 0) > 0.4:
            return "stressed"
        elif mood_percentages.get("happy", 0) > 0.4:
            return "happy"
        elif mood_percentages.get("chill", 0) > 0.4:
            return "chill"
        else:
            return "mixed"
    
    def get_recent_moods(self, hours: int = 24) -> List[HouseMood]:
        """Get recent moods from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cutoff_time = datetime.datetime.now() - datetime.timedelta(hours=hours)
        cursor.execute(
            "SELECT * FROM moods WHERE timestamp > ? ORDER BY timestamp DESC",
            (cutoff_time.isoformat(),)
        )
        
        rows = cursor.fetchall()
        conn.close()
        
        return [HouseMood(*row[1:]) for row in rows]
    
    def save_mood(self, mood: HouseMood):
        """Save mood to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO moods (timestamp, person, mood, message, confidence) VALUES (?, ?, ?, ?, ?)",
            (mood.timestamp, mood.person, mood.mood, mood.message, mood.confidence)
        )
        
        conn.commit()
        conn.close()
    
    def save_house_vibe(self, vibe: HouseVibe):
        """Save house vibe to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO house_vibes (timestamp, overall_mood, dominant_emotion, funny_interpretation, tiktok_idea, house_personality) VALUES (?, ?, ?, ?, ?, ?)",
            (vibe.timestamp, vibe.overall_mood, vibe.dominant_emotion, vibe.funny_interpretation, vibe.tiktok_idea, vibe.house_personality)
        )
        
        conn.commit()
        conn.close()
    
    def default_house_vibe(self) -> HouseVibe:
        """Return default house vibe when no data available"""
        return HouseVibe(
            overall_mood="mysterious",
            dominant_emotion="unknown",
            funny_interpretation="The house is currently in a state of quantum uncertainty. It's like Schrödinger's cat, but with more people and less actual cats.",
            tiktok_idea="POV: You live in a house where the mood is a complete mystery",
            house_personality="The House of Mystery - where anything can happen",
            timestamp=datetime.datetime.now().isoformat()
        )
    
    def process_message(self, message: str, person: str) -> str:
        """Process incoming message and return response"""
        # Analyze mood
        mood = self.analyze_mood(message, person)
        self.save_mood(mood)
        
        # Generate house vibe
        house_vibe = self.generate_house_vibe()
        self.save_house_vibe(house_vibe)
        
        # Generate response
        response = self.generate_response(mood, house_vibe)
        
        return response
    
    def generate_response(self, mood: HouseMood, house_vibe: HouseVibe) -> str:
        """Generate funny response to send back to group chat"""
        responses = {
            "happy": [
                f"🎉 {mood.person} is radiating good vibes! The house mood is: {house_vibe.overall_mood}",
                f"✨ {mood.person} just made the house 10% happier! Current vibe: {house_vibe.funny_interpretation}",
                f"🌟 {mood.person} is spreading joy like confetti! House personality: {house_vibe.house_personality}"
            ],
            "sad": [
                f"💙 {mood.person} needs some love! The house is here for you. Current vibe: {house_vibe.overall_mood}",
                f"🤗 {mood.person} is having a tough time, but the house has your back! {house_vibe.funny_interpretation}",
                f"💕 {mood.person} is feeling down, but together we're stronger! {house_vibe.house_personality}"
            ],
            "chaotic": [
                f"🤪 {mood.person} is adding to the beautiful chaos! House mood: {house_vibe.overall_mood}",
                f"🔥 {mood.person} is bringing the energy! {house_vibe.funny_interpretation}",
                f"🎭 {mood.person} is keeping things interesting! {house_vibe.house_personality}"
            ],
            "stressed": [
                f"😰 {mood.person} is stressed, but the house is here to help! Current vibe: {house_vibe.overall_mood}",
                f"💪 {mood.person} is adulting hard! {house_vibe.funny_interpretation}",
                f"🏠 {mood.person} is carrying the weight, but we're all in this together! {house_vibe.house_personality}"
            ]
        }
        
        return random.choice(responses.get(mood.mood, responses["happy"]))

# Example usage
if __name__ == "__main__":
    mood_ring = HouseMoodRing()
    
    # Simulate some messages
    test_messages = [
        ("Hey everyone! How's it going?", "Alex"),
        ("I'm so stressed about this deadline 😰", "Sarah"),
        ("Just made the best pasta ever! 🍝", "Mike"),
        ("This house is pure chaos and I love it 🤪", "Emma"),
        ("Anyone want to order pizza? I'm starving 🍕", "Jake")
    ]
    
    print("🏠 House Mood Ring - Testing Mode 🏠")
    print("=" * 50)
    
    for message, person in test_messages:
        print(f"\n{person}: {message}")
        response = mood_ring.process_message(message, person)
        print(f"House AI: {response}")
    
    # Generate final house vibe
    final_vibe = mood_ring.generate_house_vibe()
    print(f"\n🏠 FINAL HOUSE VIBE 🏠")
    print(f"Overall Mood: {final_vibe.overall_mood}")
    print(f"Dominant Emotion: {final_vibe.dominant_emotion}")
    print(f"Funny Interpretation: {final_vibe.funny_interpretation}")
    print(f"TikTok Idea: {final_vibe.tiktok_idea}")
    print(f"House Personality: {final_vibe.house_personality}")
