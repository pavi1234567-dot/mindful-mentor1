from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random
import base64
from io import BytesIO
from PIL import Image

app = FastAPI(title="Mindful Mentor API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextAnalysisRequest(BaseModel):
    text: str
    session_id: str

class SessionRequest(BaseModel):
    session_id: str

# Simple sentiment analysis
def simple_sentiment_analysis(text):
    positive_words = ["happy", "good", "great", "wonderful", "excellent", "joy", "love", "peace", "calm"]
    negative_words = ["sad", "bad", "terrible", "awful", "stress", "anxiety", "angry", "hate", "depress"]
    
    text_lower = text.lower()
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)
    
    if positive_count > negative_count:
        return "positive"
    elif negative_count > positive_count:
        return "negative"
    else:
        return "neutral"

# Meditation resources
MEDITATION_RESOURCES = {
    "stress": [
        {"title": "Deep Breathing Exercise", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Progressive Muscle Relaxation", "url": "https://www.youtube.com/embed/86HUcX8ZtAk", "type": "video"}
    ],
    "anxiety": [
        {"title": "Calming Anxiety Meditation", "url": "https://www.youtube.com/embed/O-6f5wQXSu8", "type": "video"},
        {"title": "Grounding Technique", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"}
    ],
    "positive": [
        {"title": "Gratitude Meditation", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Loving-Kindness Practice", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"}
    ],
    "default": [
        {"title": "Mindful Breathing", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"},
        {"title": "Body Scan Meditation", "url": "https://www.youtube.com/embed/4Lb5L-VEm34", "type": "video"}
    ]
}

# Mindfulness exercises
MINDFULNESS_EXERCISES = [
    "Take 5 deep breaths, focusing on the sensation of air entering and leaving your body.",
    "Notice 5 things you can see, 4 things you can touch, 3 things you can hear, 2 things you can smell, and 1 thing you can taste.",
    "Spend one minute in silence, just observing your thoughts without judgment."
]

# Motivational quotes
MOTIVATIONAL_QUOTES = [
    "The only way to do great work is to love what you do. - Steve Jobs",
    "You are enough just as you are. - Meghan Markle",
    "The present moment is filled with joy and happiness. If you are attentive, you will see it. - Thich Nhat Hanh",
    "Your calm mind is the ultimate weapon against your challenges. So relax. - Bryant McGill",
    "Feelings come and go like clouds in a windy sky. Conscious breathing is my anchor. - Thich Nhat Hanh"
]

@app.post("/api/analyze-text")
async def analyze_text(request: TextAnalysisRequest):
    """Simple text analysis without complex dependencies"""
    try:
        sentiment = simple_sentiment_analysis(request.text)
        
        return {
            "success": True,
            "mood_analysis": {
                "sentiment": sentiment,
                "primary_mood": sentiment
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Text analysis error: {str(e)}")

@app.post("/api/analyze-image")
async def analyze_image():
    """Simple image analysis placeholder"""
    try:
        return {
            "success": True,
            "emotion_analysis": {
                "dominant_emotion": "neutral",
                "mood_state": "neutral",
                "message": "Facial analysis requires additional dependencies"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image analysis error: {str(e)}")

@app.post("/api/get-recommendations")
async def get_user_recommendations(request: SessionRequest):
    """Get personalized recommendations"""
    try:
        # For simplicity, just return some recommendations
        mood = random.choice(["stress", "anxiety", "positive", "default"])
        
        return {
            "success": True,
            "recommendations": {
                "meditations": MEDITATION_RESOURCES.get(mood, MEDITATION_RESOURCES["default"]),
                "exercises": random.sample(MINDFULNESS_EXERCISES, 2),
                "quote": random.choice(MOTIVATIONAL_QUOTES)
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")

@app.post("/api/get-quote")
async def get_motivational_quote_endpoint():
    """Get a random motivational quote"""
    try:
        return {
            "success": True,
            "quote": random.choice(MOTIVATIONAL_QUOTES)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Quote retrieval error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)