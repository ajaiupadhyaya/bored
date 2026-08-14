#!/usr/bin/env python3
"""
SMS Integration for House Mood Ring
This script shows how to integrate with Twilio for SMS group chat functionality
"""

import os
from flask import Flask, request
from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse
from house_mood_ring import HouseMoodRing
import re

app = Flask(__name__)
mood_ring = HouseMoodRing()

# Twilio configuration
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")  # Your Twilio phone number

# House members and their phone numbers
HOUSE_MEMBERS = {
    "+1234567890": "Alex",
    "+1234567891": "Sarah", 
    "+1234567892": "Mike",
    "+1234567893": "Emma",
    "+1234567894": "Jake",
    "+1234567895": "Luna",
    "+1234567896": "Chris",
    "+1234567897": "Zoe"
}

def send_sms(to_number, message):
    """Send SMS using Twilio"""
    if not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN:
        print(f"Would send SMS to {to_number}: {message}")
        return
    
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=message,
            from_=TWILIO_PHONE_NUMBER,
            to=to_number
        )
        print(f"SMS sent successfully: {message.sid}")
    except Exception as e:
        print(f"Error sending SMS: {e}")

def broadcast_to_house(message, exclude_number=None):
    """Send message to all house members except the sender"""
    for phone_number, name in HOUSE_MEMBERS.items():
        if phone_number != exclude_number:
            send_sms(phone_number, message)

@app.route('/sms', methods=['POST'])
def handle_sms():
    """Handle incoming SMS messages"""
    # Get the message details
    from_number = request.form.get('From')
    message_body = request.form.get('Body', '').strip()
    
    # Get the person's name
    person = HOUSE_MEMBERS.get(from_number, "Unknown")
    
    if not message_body:
        return str(MessagingResponse())
    
    # Check for special commands
    if message_body.lower().startswith('/vibe'):
        # Get current house vibe
        vibe = mood_ring.generate_house_vibe()
        response_text = f"🏠 HOUSE VIBE 🏠\n\n"
        response_text += f"Overall Mood: {vibe.overall_mood}\n"
        response_text += f"Dominant Emotion: {vibe.dominant_emotion}\n"
        response_text += f"Funny Interpretation: {vibe.funny_interpretation}\n"
        response_text += f"TikTok Idea: {vibe.tiktok_idea}\n"
        response_text += f"House Personality: {vibe.house_personality}"
        
        # Send response back to sender
        send_sms(from_number, response_text)
        return str(MessagingResponse())
    
    elif message_body.lower().startswith('/stats'):
        # Get mood stats
        recent_moods = mood_ring.get_recent_moods(hours=24)
        mood_counts = {}
        for mood in recent_moods:
            mood_counts[mood.mood] = mood_counts.get(mood.mood, 0) + 1
        
        response_text = f"📊 HOUSE STATS (Last 24h)\n\n"
        response_text += f"Total messages: {len(recent_moods)}\n\n"
        response_text += "Mood breakdown:\n"
        for mood, count in sorted(mood_counts.items(), key=lambda x: x[1], reverse=True):
            response_text += f"  {mood}: {count}\n"
        
        send_sms(from_number, response_text)
        return str(MessagingResponse())
    
    elif message_body.lower().startswith('/help'):
        # Show help
        help_text = "🏠 HOUSE MOOD RING COMMANDS 🏠\n\n"
        help_text += "/vibe - Get current house vibe\n"
        help_text += "/stats - Get mood statistics\n"
        help_text += "/help - Show this help message\n\n"
        help_text += "Just send a regular message to share your mood!"
        
        send_sms(from_number, help_text)
        return str(MessagingResponse())
    
    # Process regular message
    try:
        # Analyze mood and get response
        response = mood_ring.process_message(message_body, person)
        
        # Send response back to sender
        send_sms(from_number, response)
        
        # Broadcast to house if it's a significant mood change
        if any(keyword in message_body.lower() for keyword in ['stressed', 'sad', 'angry', 'crying', 'help']):
            broadcast_message = f"🏠 {person} needs some support! The house is here for you! 💕"
            broadcast_to_house(broadcast_message, exclude_number=from_number)
        
    except Exception as e:
        error_response = f"Sorry, there was an error processing your message: {str(e)}"
        send_sms(from_number, error_response)
    
    return str(MessagingResponse())

@app.route('/test-sms', methods=['GET'])
def test_sms():
    """Test endpoint to send a sample SMS"""
    test_message = "🏠 House Mood Ring is now active! Send /help for commands or just share your mood!"
    
    # Send to all house members
    for phone_number in HOUSE_MEMBERS.keys():
        send_sms(phone_number, test_message)
    
    return "Test SMS sent to all house members!"

@app.route('/house-announcement', methods=['POST'])
def house_announcement():
    """Send announcement to all house members"""
    data = request.json
    message = data.get('message', '')
    
    if not message:
        return "Message is required", 400
    
    broadcast_to_house(f"🏠 HOUSE ANNOUNCEMENT 🏠\n\n{message}")
    return "Announcement sent!"

if __name__ == '__main__':
    print("🏠 House Mood Ring SMS Integration 🏠")
    print("=" * 50)
    print("This app integrates with Twilio to handle SMS messages from your house group chat")
    print()
    print("📱 Features:")
    print("  - Automatic mood analysis from SMS messages")
    print("  - Funny responses sent back to group chat")
    print("  - House vibe tracking and statistics")
    print("  - Special commands: /vibe, /stats, /help")
    print("  - Support notifications for housemates in need")
    print()
    print("🔧 Setup:")
    print("1. Get Twilio credentials from https://console.twilio.com/")
    print("2. Add your phone numbers to HOUSE_MEMBERS dictionary")
    print("3. Set environment variables:")
    print("   - TWILIO_ACCOUNT_SID")
    print("   - TWILIO_AUTH_TOKEN") 
    print("   - TWILIO_PHONE_NUMBER")
    print("4. Run: python3 sms_integration.py")
    print("5. Configure your Twilio webhook to point to /sms endpoint")
    print()
    
    if not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN:
        print("⚠️  Twilio credentials not found. Running in demo mode.")
        print("   SMS messages will be printed to console instead of sent.")
        print()
    
    app.run(debug=True, host='0.0.0.0', port=5001)


