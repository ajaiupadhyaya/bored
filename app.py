from flask import Flask, render_template, request, jsonify
import json
from house_mood_ring import HouseMoodRing
import os

app = Flask(__name__)
mood_ring = HouseMoodRing()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/mood', methods=['POST'])
def process_mood():
    data = request.json
    message = data.get('message', '')
    person = data.get('person', 'Anonymous')
    
    if not message:
        return jsonify({'error': 'Message is required'}), 400
    
    try:
        response = mood_ring.process_message(message, person)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/house-vibe', methods=['GET'])
def get_house_vibe():
    try:
        vibe = mood_ring.generate_house_vibe()
        return jsonify({
            'overall_mood': vibe.overall_mood,
            'dominant_emotion': vibe.dominant_emotion,
            'funny_interpretation': vibe.funny_interpretation,
            'tiktok_idea': vibe.tiktok_idea,
            'house_personality': vibe.house_personality,
            'timestamp': vibe.timestamp
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recent-moods', methods=['GET'])
def get_recent_moods():
    try:
        hours = request.args.get('hours', 24, type=int)
        moods = mood_ring.get_recent_moods(hours)
        return jsonify([{
            'timestamp': mood.timestamp,
            'person': mood.person,
            'mood': mood.mood,
            'message': mood.message,
            'confidence': mood.confidence
        } for mood in moods])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)


