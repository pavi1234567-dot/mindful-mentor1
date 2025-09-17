from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import base64
from io import BytesIO
from PIL import Image

from .encryption import encrypt_data, decrypt_data, generate_key
from .nlp_utils import analyze_text_sentiment
from .emotion_detection import analyze_facial_expression
from .recommendations import get_recommendations, get_motivational_quote

app = FastAPI(title="Mindful Mentor API", version="1.0.0")

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Session storage (in-memory, cleared when server restarts)
sessions = {}

class TextAnalysisRequest(BaseModel):
    text: str
    session_id: str

class ImageAnalysisRequest(BaseModel):
    image_data: str  # base64 encoded image
    session_id: str

class SessionRequest(BaseModel):
    session_id: str

@app.post("/api/analyze-text")
async def analyze_text(request: TextAnalysisRequest):
    """Analyze user text for mood and sentiment"""
    try:
        # Analyze text sentiment
        mood_analysis = analyze_text_sentiment(request.text)
        
        # Store in session (encrypted)
        if request.session_id not in sessions:
            sessions[request.session_id] = {}
        
        sessions[request.session_id]["text_analysis"] = encrypt_data(str(mood_analysis))
        sessions[request.session_id]["last_input"] = encrypt_data(request.text)
        
        return {
            "success": True,
            "mood_analysis": mood_analysis
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Text analysis error: {str(e)}")

@app.post("/api/analyze-image")
async def analyze_image(request: ImageAnalysisRequest):
    """Analyze facial expression from webcam image"""
    try:
        # Decode base64 image
        image_data = base64.b64decode(request.image_data.split(",")[1])
        image = Image.open(BytesIO(image_data))
        
        # Analyze facial expression
        emotion_analysis = analyze_facial_expression(image)
        
        # Store in session (encrypted)
        if request.session_id not in sessions:
            sessions[request.session_id] = {}
        
        sessions[request.session_id]["emotion_analysis"] = encrypt_data(str(emotion_analysis))
        
        return {
            "success": True,
            "emotion_analysis": emotion_analysis
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image analysis error: {str(e)}")

@app.post("/api/get-recommendations")
async def get_user_recommendations(request: SessionRequest):
    """Get personalized recommendations based on user mood"""
    try:
        if request.session_id not in sessions:
            raise HTTPException(status_code=404, detail="Session not found")
        
        # Get text and emotion analysis from session
        text_analysis = {}
        emotion_analysis = {}
        
        if "text_analysis" in sessions[request.session_id]:
            text_analysis_str = decrypt_data(sessions[request.session_id]["text_analysis"])
            # Convert string representation to dict
            text_analysis = eval(text_analysis_str)
        
        if "emotion_analysis" in sessions[request.session_id]:
            emotion_analysis_str = decrypt_data(sessions[request.session_id]["emotion_analysis"])
            # Convert string representation to dict
            emotion_analysis = eval(emotion_analysis_str)
        
        # Get recommendations based on analysis
        recommendations = get_recommendations(text_analysis, emotion_analysis)
        
        return {
            "success": True,
            "recommendations": recommendations
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")

@app.post("/api/get-quote")
async def get_motivational_quote_endpoint():
    """Get a random motivational quote"""
    try:
        quote = get_motivational_quote()
        return {
            "success": True,
            "quote": quote
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Quote retrieval error: {str(e)}")

@app.post("/api/clear-session")
async def clear_session(request: SessionRequest):
    """Clear user session data"""
    if request.session_id in sessions:
        del sessions[request.session_id]
    return {"success": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)