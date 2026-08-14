#!/usr/bin/env python3
"""
House Mood Ring Demo
This script demonstrates the House Mood Ring functionality
"""

from house_mood_ring import HouseMoodRing
import time

def main():
    print("🏠 House Mood Ring Demo 🏠")
    print("=" * 50)
    print("This demo shows how the House Mood Ring analyzes moods and generates funny responses!")
    print()
    
    # Initialize the mood ring
    mood_ring = HouseMoodRing()
    
    # Demo messages from different housemates
    demo_messages = [
        ("Hey everyone! How's it going?", "Alex"),
        ("I'm so stressed about this deadline 😰", "Sarah"),
        ("Just made the best pasta ever! 🍝", "Mike"),
        ("This house is pure chaos and I love it 🤪", "Emma"),
        ("Anyone want to order pizza? I'm starving 🍕", "Jake"),
        ("I'm so tired, can we just order food?", "Luna"),
        ("Why is the kitchen always a mess? 😠", "Chris"),
        ("I love living with you all! 💕", "Zoe"),
        ("The wifi is being weird again", "Alex"),
        ("I found a mysterious sock in the laundry room", "Sarah"),
        ("Who ate my leftovers? 😤", "Mike"),
        ("This house is basically a sitcom", "Emma"),
        ("I'm having the best day ever! 🌟", "Jake"),
        ("Can we please clean up the living room?", "Luna"),
        ("I'm so excited for the weekend! 🎉", "Chris"),
        ("This house is my happy place", "Zoe")
    ]
    
    print("📱 Simulating group chat messages...")
    print()
    
    for i, (message, person) in enumerate(demo_messages, 1):
        print(f"Message {i}:")
        print(f"  {person}: {message}")
        
        # Process the message
        response = mood_ring.process_message(message, person)
        print(f"  🏠 House AI: {response}")
        print()
        
        # Add a small delay for dramatic effect
        time.sleep(0.5)
    
    # Generate final house vibe
    print("🏠 FINAL HOUSE VIBE ANALYSIS 🏠")
    print("=" * 50)
    
    final_vibe = mood_ring.generate_house_vibe()
    print(f"Overall Mood: {final_vibe.overall_mood}")
    print(f"Dominant Emotion: {final_vibe.dominant_emotion}")
    print(f"Funny Interpretation: {final_vibe.funny_interpretation}")
    print(f"TikTok Idea: {final_vibe.tiktok_idea}")
    print(f"House Personality: {final_vibe.house_personality}")
    print()
    
    # Show some stats
    recent_moods = mood_ring.get_recent_moods(hours=24)
    print("📊 HOUSE STATS:")
    print(f"  Total messages analyzed: {len(recent_moods)}")
    
    # Count moods
    mood_counts = {}
    for mood in recent_moods:
        mood_counts[mood.mood] = mood_counts.get(mood.mood, 0) + 1
    
    print("  Mood breakdown:")
    for mood, count in sorted(mood_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"    {mood}: {count}")
    
    print()
    print("🎉 Demo complete! The House Mood Ring is working perfectly!")
    print("💡 Try running 'python3 app.py' to start the web interface!")

if __name__ == "__main__":
    main()


