"""
House Mood Ring Configuration
Customize your house settings here!
"""

# House Members - Add your housemates here!
HOUSE_MEMBERS = [
    "Alex", "Sarah", "Mike", "Emma", "Jake", "Luna", "Chris", "Zoe"
]

# Customize mood keywords for better detection
MOOD_KEYWORDS = {
    "happy": [
        "happy", "great", "awesome", "amazing", "love", "excited", "yay", 
        "😊", "🎉", "🌟", "💕", "best", "fantastic", "wonderful", "perfect"
    ],
    "sad": [
        "sad", "down", "depressed", "crying", "😢", "💔", "worried", 
        "upset", "disappointed", "heartbroken", "lonely", "miserable"
    ],
    "angry": [
        "angry", "mad", "furious", "annoyed", "😠", "🔥", "pissed", 
        "rage", "irritated", "frustrated", "livid", "outraged"
    ],
    "stressed": [
        "stressed", "overwhelmed", "busy", "deadline", "😰", "💀", 
        "anxious", "worried", "pressure", "exhausted", "burnout"
    ],
    "chill": [
        "chill", "relaxed", "calm", "peaceful", "😌", "zen", "cozy", 
        "mellow", "serene", "tranquil", "laid back", "easygoing"
    ],
    "chaotic": [
        "chaos", "crazy", "wild", "insane", "🤪", "🔥", "unhinged", 
        "madness", "mayhem", "pandemonium", "bedlam", "turmoil"
    ],
    "hungry": [
        "hungry", "food", "eat", "snack", "🍕", "🍔", "starving", 
        "famished", "ravenous", "peckish", "craving", "munchies"
    ],
    "tired": [
        "tired", "sleepy", "exhausted", "😴", "zzz", "bed", "drained", 
        "fatigued", "weary", "beat", "worn out", "spent"
    ]
}

# Customize funny interpretations
FUNNY_INTERPRETATIONS = {
    "chaotic": [
        "The house is currently operating at maximum chaos levels. It's like a sitcom where everyone forgot they're not actually characters in a TV show.",
        "Your house has achieved peak unhinged energy. It's giving 'college dorm meets reality TV show' vibes.",
        "The collective brain cell count is at an all-time low, but the entertainment value is through the roof!",
        "It's like watching a group of adults try to adult, but failing spectacularly in the most endearing way possible.",
        "The house is in full chaos mode. It's like a tornado of good intentions and questionable life choices.",
        "Your house has reached maximum entropy. It's beautiful chaos, like a Jackson Pollock painting but with more pizza."
    ],
    "chill": [
        "The house has achieved zen master status. Everyone is just vibing like they're in a meditation retreat.",
        "Your house is currently operating at maximum chill levels. It's like a spa, but with more snacks and less judgment.",
        "The collective energy is so peaceful, even the houseplants are probably meditating.",
        "Everyone is just existing in perfect harmony, like a well-oiled machine that runs on good vibes and takeout.",
        "The house is in full zen mode. It's like a Buddhist monastery, but with better wifi and more memes.",
        "Your house has achieved peak chill energy. It's giving 'Sunday morning coffee' vibes all day long."
    ],
    "stressed": [
        "The house is currently operating at maximum stress levels. It's like a pressure cooker, but with more deadlines and less actual cooking.",
        "Your house has achieved peak adulting energy. Everyone is stressed, but at least you're stressed together!",
        "The collective anxiety is so high, even the coffee is probably stressed about being consumed.",
        "It's like watching a group of people try to juggle life, but they're all juggling different things and occasionally dropping them.",
        "The house is in full stress mode. It's like a beehive, but instead of honey, everyone's making anxiety.",
        "Your house has reached maximum adulting levels. It's like a corporate office, but with more sweatpants and less HR."
    ],
    "happy": [
        "The house is currently operating at maximum joy levels. It's like a happiness factory, but with more laughter and less actual production.",
        "Your house has achieved peak good vibes energy. Everyone is just radiating positivity like human sunbeams.",
        "The collective happiness is so high, even the house itself is probably smiling.",
        "It's like watching a group of people who actually enjoy each other's company. Revolutionary concept!",
        "The house is in full joy mode. It's like a Disney movie, but with more realistic problems and better music.",
        "Your house has achieved peak happiness energy. It's giving 'golden retriever energy' vibes all around."
    ]
}

# Customize TikTok ideas
TIKTOK_IDEAS = {
    "chaotic": [
        "POV: You live in a house where everyone is just vibing in their own little world of chaos",
        "Day in the life of a house that's basically a sitcom waiting to happen",
        "House tour: The chaos edition (featuring mystery smells and questionable life choices)",
        "Rating our house's chaos level from 1-10 (spoiler: it's off the charts)",
        "POV: You live in a house where the energy is unhinged but in the best way",
        "House rules: There are no rules (chaos edition)"
    ],
    "chill": [
        "POV: You live in a house where everyone is just peacefully existing",
        "Day in the life of a house that's basically a meditation retreat",
        "House tour: The zen edition (featuring good vibes and zero drama)",
        "Rating our house's chill level from 1-10 (spoiler: it's maximum)",
        "POV: You live in a house where the energy is so peaceful it's almost spiritual",
        "House rules: Just vibe (chill edition)"
    ],
    "stressed": [
        "POV: You live in a house where everyone is just trying to adult",
        "Day in the life of a house that's basically a pressure cooker",
        "House tour: The stressed edition (featuring deadlines and existential dread)",
        "Rating our house's stress level from 1-10 (spoiler: it's concerning)",
        "POV: You live in a house where everyone is adulting hard",
        "House rules: Stress is mandatory (adulting edition)"
    ],
    "happy": [
        "POV: You live in a house where everyone is just radiating good energy",
        "Day in the life of a house that's basically a happiness factory",
        "House tour: The joy edition (featuring laughter and good vibes)",
        "Rating our house's happiness level from 1-10 (spoiler: it's off the charts)",
        "POV: You live in a house where the energy is pure joy",
        "House rules: Happiness is mandatory (joy edition)"
    ]
}

# Customize house personalities
HOUSE_PERSONALITIES = {
    "chaotic": "The House of Beautiful Chaos - where plans go to die and memories are made",
    "chill": "The House of Eternal Zen - where stress goes to die and peace is made",
    "stressed": "The House of Maximum Adulting - where deadlines live and sleep goes to die",
    "happy": "The House of Infinite Joy - where happiness lives and sadness goes to die",
    "mixed": "The House of Beautiful Chaos - where plans go to die and memories are made"
}

# Customize response templates
RESPONSE_TEMPLATES = {
    "happy": [
        "🎉 {person} is radiating good vibes! The house mood is: {overall_mood}",
        "✨ {person} just made the house 10% happier! Current vibe: {funny_interpretation}",
        "🌟 {person} is spreading joy like confetti! House personality: {house_personality}"
    ],
    "sad": [
        "💙 {person} needs some love! The house is here for you. Current vibe: {overall_mood}",
        "🤗 {person} is having a tough time, but the house has your back! {funny_interpretation}",
        "💕 {person} is feeling down, but together we're stronger! {house_personality}"
    ],
    "chaotic": [
        "🤪 {person} is adding to the beautiful chaos! House mood: {overall_mood}",
        "🔥 {person} is bringing the energy! {funny_interpretation}",
        "🎭 {person} is keeping things interesting! {house_personality}"
    ],
    "stressed": [
        "😰 {person} is stressed, but the house is here to help! Current vibe: {overall_mood}",
        "💪 {person} is adulting hard! {funny_interpretation}",
        "🏠 {person} is carrying the weight, but we're all in this together! {house_personality}"
    ],
    "hungry": [
        "🍕 {person} is hungry! Time for a house meal! Current vibe: {overall_mood}",
        "🍔 {person} needs food! {funny_interpretation}",
        "🍽️ {person} is ready to eat! {house_personality}"
    ],
    "tired": [
        "😴 {person} is tired! Time for some rest! Current vibe: {overall_mood}",
        "💤 {person} needs sleep! {funny_interpretation}",
        "🛏️ {person} is ready for bed! {house_personality}"
    ]
}

# Database settings
DATABASE_PATH = "house_moods.db"

# API settings
OPENAI_MODEL = "gpt-3.5-turbo"
OPENAI_MAX_TOKENS = 10

# Web app settings
WEB_HOST = "0.0.0.0"
WEB_PORT = 5000
WEB_DEBUG = True

# SMS settings (for Twilio integration)
SMS_HOST = "0.0.0.0"
SMS_PORT = 5001
SMS_DEBUG = True


