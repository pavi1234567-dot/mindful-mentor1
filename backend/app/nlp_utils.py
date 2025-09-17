from transformers import pipeline
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import re

# Download required NLTK data
nltk.download('vader_lexicon', quiet=True)

# Initialize sentiment analyzer
sia = SentimentIntensityAnalyzer()

# Initialize zero-shot classification pipeline
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

def analyze_text_sentiment(text):
    """Analyze text for mood and sentiment using multiple approaches"""
    
    # Clean text
    text = re.sub(r'[^\w\s]', '', text)
    
    # Get NLTK sentiment scores
    sentiment_scores = sia.polarity_scores(text)
    
    # Zero-shot classification for mental states
    candidate_labels = ["stress", "anxiety", "burnout", "positivity", "neutral"]
    zero_shot_result = classifier(text, candidate_labels)
    
    # Combine results
    result = {
        "sentiment": {
            "positive": sentiment_scores["pos"],
            "negative": sentiment_scores["neg"],
            "neutral": sentiment_scores["neu"],
            "compound": sentiment_scores["compound"]
        },
        "mental_states": dict(zip(zero_shot_result["labels"], zero_shot_result["scores"])),
        "primary_mood": determine_primary_mood(sentiment_scores, zero_shot_result)
    }
    
    return result

def determine_primary_mood(sentiment_scores, zero_shot_result):
    """Determine the primary mood based on sentiment and mental state analysis"""
    # If negative sentiment is high, check mental states
    if sentiment_scores["neg"] > 0.5:
        mental_state_scores = dict(zip(zero_shot_result["labels"], zero_shot_result["scores"]))
        
        # Find the mental state with highest probability
        max_score = 0
        primary_mood = "negative"
        
        for state, score in mental_state_scores.items():
            if score > max_score and state != "positivity" and state != "neutral":
                max_score = score
                primary_mood = state
        
        return primary_mood
    elif sentiment_scores["pos"] > 0.6:
        return "positive"
    else:
        return "neutral"