#!/usr/bin/env python3
"""
House Mood Ring Setup Script
This script helps you set up the House Mood Ring app
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False
    return True

def create_env_file():
    """Create .env file with API keys"""
    env_file = ".env"
    if os.path.exists(env_file):
        print("📄 .env file already exists")
        return True
    
    print("🔑 Creating .env file for API keys...")
    env_content = """# House Mood Ring API Keys
# Get your OpenAI API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Twilio for SMS integration
# Get your Twilio credentials from: https://console.twilio.com/
TWILIO_ACCOUNT_SID=your_twilio_account_sid_here
TWILIO_AUTH_TOKEN=your_twilio_auth_token_here
"""
    
    with open(env_file, 'w') as f:
        f.write(env_content)
    
    print("✅ .env file created!")
    print("⚠️  Please edit .env file and add your API keys")
    return True

def test_installation():
    """Test if the installation works"""
    print("🧪 Testing installation...")
    try:
        from house_mood_ring import HouseMoodRing
        mood_ring = HouseMoodRing()
        print("✅ House Mood Ring imported successfully!")
        return True
    except Exception as e:
        print(f"❌ Error testing installation: {e}")
        return False

def main():
    print("🏠 House Mood Ring Setup 🏠")
    print("=" * 40)
    
    # Install requirements
    if not install_requirements():
        print("❌ Setup failed at package installation")
        return
    
    # Create .env file
    if not create_env_file():
        print("❌ Setup failed at .env file creation")
        return
    
    # Test installation
    if not test_installation():
        print("❌ Setup failed at testing")
        return
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Edit .env file and add your OpenAI API key")
    print("2. Run: python app.py")
    print("3. Open http://localhost:5000 in your browser")
    print("4. Start sharing moods with your housemates!")
    
    print("\n💡 Tips:")
    print("- The app works without OpenAI API key, but AI mood analysis will be limited")
    print("- You can customize house members in house_mood_ring.py")
    print("- Check the database file house_moods.db for stored moods")

if __name__ == "__main__":
    main()


