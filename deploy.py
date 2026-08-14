#!/usr/bin/env python3
"""
House Mood Ring Deployment Script
This script helps you deploy the House Mood Ring to various platforms
"""

import os
import subprocess
import sys
import json

def create_heroku_files():
    """Create files needed for Heroku deployment"""
    print("🚀 Creating Heroku deployment files...")
    
    # Create Procfile
    with open("Procfile", "w") as f:
        f.write("web: python3 app.py\n")
    
    # Create runtime.txt
    with open("runtime.txt", "w") as f:
        f.write("python-3.9.18\n")
    
    # Create .gitignore
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/

# Environment variables
.env

# Database
*.db
*.sqlite3

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
"""
    
    with open(".gitignore", "w") as f:
        f.write(gitignore_content)
    
    print("✅ Heroku files created!")

def create_docker_files():
    """Create Docker files for containerized deployment"""
    print("🐳 Creating Docker files...")
    
    # Create Dockerfile
    dockerfile_content = """FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python3", "app.py"]
"""
    
    with open("Dockerfile", "w") as f:
        f.write(dockerfile_content)
    
    # Create docker-compose.yml
    compose_content = """version: '3.8'

services:
  house-mood-ring:
    build: .
    ports:
      - "5000:5000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - TWILIO_ACCOUNT_SID=${TWILIO_ACCOUNT_SID}
      - TWILIO_AUTH_TOKEN=${TWILIO_AUTH_TOKEN}
    volumes:
      - ./house_moods.db:/app/house_moods.db
    restart: unless-stopped
"""
    
    with open("docker-compose.yml", "w") as f:
        f.write(compose_content)
    
    print("✅ Docker files created!")

def create_vercel_config():
    """Create Vercel configuration for serverless deployment"""
    print("▲ Creating Vercel configuration...")
    
    # Create vercel.json
    vercel_config = {
        "version": 2,
        "builds": [
            {
                "src": "app.py",
                "use": "@vercel/python"
            }
        ],
        "routes": [
            {
                "src": "/(.*)",
                "dest": "app.py"
            }
        ],
        "env": {
            "OPENAI_API_KEY": "@openai_api_key",
            "TWILIO_ACCOUNT_SID": "@twilio_account_sid",
            "TWILIO_AUTH_TOKEN": "@twilio_auth_token"
        }
    }
    
    with open("vercel.json", "w") as f:
        json.dump(vercel_config, f, indent=2)
    
    print("✅ Vercel configuration created!")

def create_railway_config():
    """Create Railway configuration"""
    print("🚂 Creating Railway configuration...")
    
    # Create railway.toml
    railway_config = """[build]
builder = "NIXPACKS"

[deploy]
startCommand = "python3 app.py"
restartPolicyType = "ON_FAILURE"
restartPolicyMaxRetries = 10

[env]
OPENAI_API_KEY = ""
TWILIO_ACCOUNT_SID = ""
TWILIO_AUTH_TOKEN = ""
"""
    
    with open("railway.toml", "w") as f:
        f.write(railway_config)
    
    print("✅ Railway configuration created!")

def show_deployment_instructions():
    """Show deployment instructions for different platforms"""
    print("\n🚀 DEPLOYMENT INSTRUCTIONS 🚀")
    print("=" * 50)
    
    print("\n📱 HEROKU DEPLOYMENT:")
    print("1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli")
    print("2. Login: heroku login")
    print("3. Create app: heroku create your-house-mood-ring")
    print("4. Set environment variables:")
    print("   heroku config:set OPENAI_API_KEY=your_key_here")
    print("   heroku config:set TWILIO_ACCOUNT_SID=your_sid_here")
    print("   heroku config:set TWILIO_AUTH_TOKEN=your_token_here")
    print("5. Deploy: git push heroku main")
    print("6. Open: heroku open")
    
    print("\n🐳 DOCKER DEPLOYMENT:")
    print("1. Build image: docker build -t house-mood-ring .")
    print("2. Run container: docker run -p 5000:5000 house-mood-ring")
    print("3. Or use docker-compose: docker-compose up")
    
    print("\n▲ VERCEL DEPLOYMENT:")
    print("1. Install Vercel CLI: npm i -g vercel")
    print("2. Login: vercel login")
    print("3. Deploy: vercel")
    print("4. Set environment variables in Vercel dashboard")
    
    print("\n🚂 RAILWAY DEPLOYMENT:")
    print("1. Install Railway CLI: npm install -g @railway/cli")
    print("2. Login: railway login")
    print("3. Deploy: railway up")
    print("4. Set environment variables in Railway dashboard")
    
    print("\n🌐 LOCAL DEPLOYMENT:")
    print("1. Run: python3 app.py")
    print("2. Open: http://localhost:5000")
    print("3. For SMS integration: python3 sms_integration.py")

def main():
    print("🏠 House Mood Ring Deployment Setup 🏠")
    print("=" * 50)
    
    print("This script will create deployment files for various platforms.")
    print()
    
    # Create deployment files
    create_heroku_files()
    create_docker_files()
    create_vercel_config()
    create_railway_config()
    
    # Show instructions
    show_deployment_instructions()
    
    print("\n🎉 Deployment files created successfully!")
    print("Choose your preferred platform and follow the instructions above.")

if __name__ == "__main__":
    main()


