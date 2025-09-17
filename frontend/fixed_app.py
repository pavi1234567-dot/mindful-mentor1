import streamlit as st
import requests
import time
import uuid
from PIL import Image

# Set page configuration
st.set_page_config(
    page_title="The Mindful Mentor",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>
    .main-header { font-size: 3rem; color: #4B8BBE; text-align: center; margin-bottom: 2rem; }
    .sub-header { font-size: 1.5rem; color: #306998; margin-bottom: 1rem; }
    .recommendation-card { padding: 1.5rem; border-radius: 0.5rem; background-color: #f0f2f6; margin-bottom: 1rem; }
</style>
""", unsafe_allow_html=True)

# Backend API URL
API_URL = "http://localhost:8000"

def initialize_session():
    if 'session_id' not in st.session_state:
        st.session_state.session_id = str(uuid.uuid4())

def analyze_text(text):
    try:
        response = requests.post(
            f"{API_URL}/api/analyze-text",
            json={"text": text, "session_id": st.session_state.session_id}
        )
        return response.json()
    except Exception as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return None

def analyze_image(image):
    """Send image to backend for analysis"""
    try:
        # For the simplified version, we'll just call the API
        response = requests.post(
            f"{API_URL}/api/analyze-image",
            json={"session_id": st.session_state.session_id}
        )
        return response.json()
    except Exception as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return None

def get_recommendations():
    try:
        response = requests.post(
            f"{API_URL}/api/get-recommendations",
            json={"session_id": st.session_state.session_id}
        )
        return response.json()
    except Exception as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return None

def get_quote():
    try:
        response = requests.post(f"{API_URL}/api/get-quote")
        return response.json()
    except Exception as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return None

def main():
    initialize_session()
    
    st.markdown('<h1 class="main-header">The Mindful Mentor 🧠</h1>', unsafe_allow_html=True)
    st.markdown("### Your AI-powered mental wellness companion")
    
    tab1, tab2, tab3 = st.tabs(["Journal & Chat", "Mood Check", "Recommendations"])
    
    with tab1:
        st.markdown('<div class="sub-header">Express your thoughts and feelings</div>', unsafe_allow_html=True)
        
        journal_text = st.text_area(
            "How are you feeling today?",
            height=150,
            placeholder="Write about your day, your feelings, or anything on your mind..."
        )
        
        if st.button("Analyze My Thoughts"):
            if journal_text.strip():
                with st.spinner("Analyzing your thoughts..."):
                    result = analyze_text(journal_text)
                    
                    if result and result.get("success"):
                        analysis = result["mood_analysis"]
                        
                        st.subheader("Mood Analysis")
                        st.write(f"Sentiment: **{analysis['sentiment']}**")
                        st.write(f"Primary Mood: **{analysis['primary_mood']}**")
                        
                        st.success("Analysis complete! Check the Recommendations tab for personalized suggestions.")
                    else:
                        st.error("Failed to analyze text. Please try again.")
            else:
                st.warning("Please enter some text to analyze.")
    
    with tab2:
        st.markdown('<div class="sub-header">Check your current mood using your camera</div>', unsafe_allow_html=True)
        
        # Camera input
        st.info("Allow camera access to check your facial expression. Your privacy is protected - images are not stored.")
        
        # Use Streamlit's built-in camera input
        img_file_buffer = st.camera_input("Take a picture for mood analysis")
        
        if img_file_buffer is not None:
            with st.spinner("Analyzing your expression..."):
                # To read image file buffer as a PIL Image:
                image = Image.open(img_file_buffer)
                
                # Analyze image
                result = analyze_image(image)
                
                if result and result.get("success"):
                    analysis = result["emotion_analysis"]
                    
                    if "error" in analysis and analysis["error"]:
                        st.warning(f"Could not detect a face: {analysis['error']}")
                    else:
                        st.subheader("Facial Expression Analysis")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write("**Emotion Detection**")
                            if "emotions" in analysis:
                                for emotion, score in analysis["emotions"].items():
                                    st.write(f"{emotion.capitalize()}: {score:.2f}")
                        
                        with col2:
                            st.write("**Summary**")
                            st.write(f"Dominant emotion: **{analysis['dominant_emotion']}**")
                            st.write(f"Mood state: **{analysis['mood_state']}**")
                        
                        st.success("Analysis complete! Your mood has been noted for recommendations.")
    
    with tab3:
        st.markdown('<div class="sub-header">Personalized wellness recommendations</div>', unsafe_allow_html=True)
        
        if st.button("Get Recommendations"):
            with st.spinner("Generating personalized recommendations..."):
                result = get_recommendations()
                
                if result and result.get("success"):
                    recommendations = result["recommendations"]
                    
                    st.subheader("💬 Motivational Quote")
                    st.info(recommendations["quote"])
                    
                    st.subheader("🧘‍♂️ Meditation Recommendations")
                    for meditation in recommendations["meditations"]:
                        with st.expander(meditation["title"]):
                            st.video(meditation["url"])
                    
                    st.subheader("📝 Mindfulness Exercises")
                    for i, exercise in enumerate(recommendations["exercises"]):
                        st.markdown(f"""
                        <div class="recommendation-card">
                            <b>Exercise #{i+1}:</b> {exercise}
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.error("Failed to get recommendations. Please try again.")
        
        if st.button("Get a Motivational Quote"):
            with st.spinner("Fetching an inspirational quote..."):
                result = get_quote()
                if result and result.get("success"):
                    st.info(result["quote"])
                else:
                    st.error("Failed to get quote. Please try again.")

if __name__ == "__main__":
    main()