import requests
import random

# Meditation resources (curated links)
MEDITATION_RESOURCES = {
    "stress": [
        {"title": "Deep Breathing Exercise", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Progressive Muscle Relaxation", "url": "https://www.youtube.com/embed/86HUcX8ZtAk", "type": "video"},
        {"title": "5-Minute Stress Relief", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"}
    ],
    "anxiety": [
        {"title": "Calming Anxiety Meditation", "url": "https://www.youtube.com/embed/O-6f5wQXSu8", "type": "video"},
        {"title": "Grounding Technique", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Mindfulness for Anxiety", "url": "https://www.youtube.com/embed/ssss7V1_eyA", "type": "video"}
    ],
    "burnout": [
        {"title": "Restorative Yoga", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Mindful Breathing", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Self-Compassion Practice", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"}
    ],
    "positive": [
        {"title": "Gratitude Meditation", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Loving-Kindness Practice", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Joyful Movement", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"}
    ],
    "default": [
        {"title": "Mindful Breathing", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Body Scan Meditation", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "5-Minute Mindfulness", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"}
    ]
}

# Mindfulness exercises
MINDFULNESS_EXERCISES = [
    "Take 5 deep breaths, focusing on the sensation of air entering and leaving your body.",
    "Notice 5 things you can see, 4 things you can touch, 3 things you can hear, 2 things you can smell, and 1 thing you can taste.",
    "Spend one minute in silence, just observing your thoughts without judgment.",
    "Take a short walk and pay attention to each step and the sensations in your body.",
    "Practice gratitude by listing three things you're thankful for today."
]

def get_motivational_quote():
    """Fetch a random motivational quote from ZenQuotes API"""
    try:
        response = requests.get("https://zenquotes.io/api/random")
        data = response.json()
        if data and len(data) > 0:
            return f"{data[0]['q']} - {data[0]['a']}"
    except:
        # Fallback quotes if API fails
        fallback_quotes = [
            "The only way to do great work is to love what you do. - Steve Jobs",
            "You are enough just as you are. - Meghan Markle",
            "The present moment is filled with joy and happiness. If you are attentive, you will see it. - Thich Nhat Hanh",
            "Your calm mind is the ultimate weapon against your challenges. So relax. - Bryant McGill",
            "Feelings come and go like clouds in a windy sky. Conscious breathing is my anchor. - Thich Nhat Hanh"
        ]
        return random.choice(fallback_quotes)
    
    return "Be present in all things and thankful for all things. - Maya Angelou"

def get_recommendations(text_analysis, emotion_analysis):
    """Generate personalized recommendations based on mood analysis"""
    recommendations = {
        "meditations": [],
        "exercises": [],
        "quote": get_motivational_quote()
    }
    
    # Determine primary mood state
    primary_mood = "default"
    
    if text_analysis and "primary_mood" in text_analysis:
        primary_mood = text_analysis["primary_mood"]
    
    if emotion_analysis and "mood_state" in emotion_analysis:
        # If both text and emotion analysis available, prioritize text for now
        if primary_mood == "default" or primary_mood == "neutral":
            primary_mood = emotion_analysis["mood_state"]
    
    # Get meditation recommendations based on mood
    if primary_mood in MEDITATION_RESOURCES:
        recommendations["meditations"] = MEDITATION_RESOURCES[primary_mood]
    else:
        recommendations["meditations"] = MEDITATION_RESOURCES["default"]
    
    # Get mindfulness exercises
    recommendations["exercises"] = random.sample(MINDFULNESS_EXERCISES, 2)
    
    return recommendations