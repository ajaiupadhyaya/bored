# 🏠 House Mood Ring 🏠

An AI-powered mood tracker for your house that turns your group chat into a hilarious vibe analyzer!

## What It Does

- **Tracks everyone's moods** from group chat messages
- **Generates funny interpretations** of your house's collective energy
- **Creates TikTok content ideas** based on your house vibe
- **Sends hilarious responses** back to your group chat
- **Tracks house personality** over time

## Features

- 🎭 **Mood Analysis**: Detects emotions from text messages
- 🤖 **AI-Powered**: Uses OpenAI to understand complex moods
- 📱 **Web Interface**: Beautiful, modern UI for easy interaction
- 🎬 **TikTok Ideas**: Generates content ideas based on house vibes
- 📊 **Mood Tracking**: Stores and analyzes mood trends
- 🏠 **House Personality**: Develops a unique personality for your house

## Quick Start

1. **Run the setup script:**
   ```bash
   python setup.py
   ```

2. **Add your OpenAI API key** (optional but recommended):
   - Edit `.env` file
   - Add your OpenAI API key from [OpenAI Platform](https://platform.openai.com/api-keys)

3. **Start the app:**
   ```bash
   python app.py
   ```

4. **Open your browser:**
   - Go to `http://localhost:5000`
   - Start sharing moods!

## How It Works

1. **Share a message** about how you're feeling
2. **AI analyzes** your mood and the house's collective vibe
3. **Get hilarious responses** and TikTok content ideas
4. **Track trends** over time to see how your house evolves

## Example Responses

- *"The house is currently operating at maximum chaos levels. It's like a sitcom where everyone forgot they're not actually characters in a TV show."*
- *"Your house has achieved peak unhinged energy. It's giving 'college dorm meets reality TV show' vibes."*
- *"The collective brain cell count is at an all-time low, but the entertainment value is through the roof!"*

## Customization

- **House Members**: Edit the `house_members` list in `house_mood_ring.py`
- **Mood Keywords**: Add more emotion detection keywords
- **Response Templates**: Customize the funny responses
- **TikTok Ideas**: Add more content generation prompts

## Tech Stack

- **Backend**: Python, Flask
- **AI**: OpenAI GPT-3.5-turbo
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Optional**: Twilio for SMS integration

## Files

- `house_mood_ring.py` - Main mood analysis engine
- `app.py` - Flask web application
- `templates/index.html` - Web interface
- `setup.py` - Installation script
- `requirements.txt` - Python dependencies

## Future Ideas

- 📱 **SMS Integration**: Connect to your group chat
- 🎵 **Spotify Integration**: Match music to house mood
- 📍 **Location Tracking**: "Who's home" features
- 🎮 **Gamification**: Points for mood sharing
- 📊 **Analytics Dashboard**: Detailed mood trends
- 🤖 **Voice Commands**: "Hey House, what's the vibe?"

## Contributing

Feel free to add more funny responses, mood detection keywords, or new features!

## License

MIT License - Use it, modify it, make it your own!

---

*Made with ❤️ for houses that need more chaos and laughter*