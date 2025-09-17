from deepface import DeepFace
from PIL import Image
import numpy as np
import io

def analyze_facial_expression(image):
    """Analyze facial expression from image using DeepFace"""
    try:
        # Convert PIL Image to numpy array
        img_array = np.array(image)
        
        # Analyze face for emotions
        analysis = DeepFace.analyze(
            img_path=img_array,
            actions=['emotion'],
            enforce_detection=False,
            detector_backend='opencv',
            silent=True
        )
        
        if isinstance(analysis, list) and len(analysis) > 0:
            # Get the first face detected
            emotions = analysis[0]['emotion']
            
            # Find dominant emotion
            dominant_emotion = max(emotions.items(), key=lambda x: x[1])[0]
            
            return {
                "emotions": emotions,
                "dominant_emotion": dominant_emotion,
                "mood_state": map_emotion_to_mood(dominant_emotion)
            }
        else:
            return {
                "error": "No face detected",
                "emotions": {},
                "dominant_emotion": "unknown",
                "mood_state": "neutral"
            }
            
    except Exception as e:
        return {
            "error": str(e),
            "emotions": {},
            "dominant_emotion": "unknown",
            "mood_state": "neutral"
        }

def map_emotion_to_mood(emotion):
    """Map facial emotion to broader mood state"""
    emotion_mapping = {
        "happy": "positive",
        "sad": "sadness",
        "angry": "stress",
        "fear": "anxiety",
        "disgust": "discomfort",
        "surprise": "surprise",
        "neutral": "neutral"
    }
    return emotion_mapping.get(emotion, "neutral")