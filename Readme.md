The Mindful Mentor 🧠
An AI-powered mental wellness companion that provides personalized mood analysis, facial expression detection, and wellness recommendations.

🌟 Features
🤖 AI-Powered Analysis
Text Sentiment Analysis: Analyze your journal entries for mood patterns

Facial Emotion Detection: Use your webcam to detect emotions and mood states

Zero-shot Classification: Identify mental states like stress, anxiety, burnout, and positivity

💡 Personalized Recommendations
Guided Meditations: Curated meditation videos based on your current mood

Mindfulness Exercises: Practical exercises to practice in the moment

Motivational Quotes: Inspirational quotes to uplift your spirits

🔒 Privacy-Focused
No Data Storage: All analysis happens in real-time, no data is stored

Session-Only: Everything is cleared when you close the browser

End-to-End Encryption: Temporary data is encrypted for security

🚀 Quick Start
Prerequisites
Python 3.9 or higher

pip (Python package manager)

Webcam (for facial emotion detection)

Installation
Clone or Download the Project

bash
# Navigate to your desired directory
cd C:\Users\YourUsername\Desktop
Set up the Backend

bash
cd mindful-mentor1\backend
pip install -r requirements.txt
python -c "import nltk; nltk.download('vader_lexicon')"
Set up the Frontend

bash
cd ..\frontend
pip install -r requirements.txt
Running the Application
Start the Backend Server (Terminal 1)

bash
cd backend
python -m app.simple_main
Server will start at: http://localhost:8000

Start the Frontend (Terminal 2)

bash
cd frontend
streamlit run app.py
Application will open at: http://localhost:8501

🎯 How to Use
1. Journal & Chat Tab
Write about your feelings, thoughts, or daily experiences

Click "Analyze My Thoughts" to get AI-powered mood analysis

View sentiment scores and mental state classification

2. Mood Check Tab
Allow camera access when prompted

Click the camera to capture your expression

Get instant facial emotion analysis with dominant emotion detection

3. Recommendations Tab
Click "Get Recommendations" for personalized wellness suggestions

Access guided meditation videos based on your mood

Practice mindfulness exercises tailored to your needs

Get inspirational quotes to boost your mood

🛠️ Technical Architecture
Frontend (Streamlit)
Framework: Streamlit 1.28.1

UI Components: Custom CSS-styled interface

Camera Access: Built-in webcam integration

Responsive Design: Mobile-friendly layout

Backend (FastAPI)
Framework: FastAPI 0.104.1

NLP Processing: Hugging Face Transformers + NLTK

Emotion Detection: DeepFace for facial analysis

API Endpoints: RESTful JSON API

AI Components
Text Analysis: BART-large-mnli zero-shot classification

Sentiment Analysis: NLTK Vader SentimentIntensityAnalyzer

Facial Emotion: DeepFace with OpenCV backend

Recommendation Engine: Mood-based content curation

🔧 API Endpoints
Endpoint	         Method	        Description
/api/analyze-text	  POST	       Analyze text for mood and sentiment
/api/analyze-image	  POST	       Analyze facial expressions from image
/api/get-recommendations	POST   Get personalized recommendations
/api/get-quote	      POST	       Fetch random motivational quote
/api/clear-session	 POST	       Clear user session data
🐛 Troubleshooting
Common Issues
Port Already in Use

bash
# Find processes using ports
netstat -ano | findstr :8000
netstat -ano | findstr :8501
Dependency Installation Issues

bash
pip install --upgrade pip
pip install numpy==1.24.3
Webcam Access Problems

Use Chrome or Firefox

Allow camera permissions in browser

Ensure no other app is using the camera

Module Not Found Errors

bash
# Reinstall requirements
pip install -r requirements.txt --force-reinstall
Backend Specific Issues
If you encounter DeepFace/TensorFlow issues, the application will automatically fall back to simplified mode that provides core functionality without facial analysis.

🌐 Deployment Options
Local Development
Follow the quick start instructions above for local testing and development.

Docker Deployment
bash
# Build and run with Docker Compose
docker-compose up --build
Cloud Deployment
Streamlit Sharing (Frontend)
Create GitHub repository with your code

Connect to Streamlit Cloud

Set main file to frontend/app.py

Add environment variables as needed

Render/Heroku (Backend)
Add Procfile with: web: uvicorn app.main:app --host=0.0.0.0 --port=$PORT

Connect your repository

Deploy with automatic build packs

📁 Project Structure
text
mindful-mentor1/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── simple_main.py       # Simplified version
│   │   ├── nlp_utils.py         # Text analysis functions
│   │   ├── emotion_detection.py # Facial emotion detection
│   │   ├── recommendations.py   # Recommendation engine
│   │   └── encryption.py        # Data encryption utilities
│   ├── requirements.txt         # Backend dependencies
│   └── Dockerfile              # Backend container config
├── frontend/
│   ├── app.py                  # Streamlit application
│   ├── simple_app.py           # Simplified frontend
│   ├── requirements.txt        # Frontend dependencies
│   └── Dockerfile             # Frontend container config
├── docker-compose.yml          # Multi-container setup
└── README.md                  # This file
🔮 Future Enhancements
Voice note analysis for mood detection

Progress tracking and mood history

Integration with wellness apps (Calm, Headspace)

Multi-language support

Advanced AI models for better accuracy

Mobile app version

🤝 Contributing
We welcome contributions! Please feel free to submit pull requests or open issues for bugs and feature requests.

Development Setup
Fork the repository

Create a feature branch

Make your changes

Test thoroughly

Submit a pull request

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

⚠️ Disclaimer
The Mindful Mentor is not a substitute for professional mental health care, diagnosis, or treatment. Always seek the advice of qualified health providers with any questions about medical or mental health conditions.

🆘 Support
If you encounter any issues or have questions:

Check the troubleshooting section above

Review the FastAPI documentation: https://fastapi.tiangolo.com/

Review the Streamlit documentation: https://docs.streamlit.io/

Open an issue on GitHub with detailed error messages

The Mindful Mentor - Your AI companion for mental wellness and mindfulness journey. 🧠✨

Remember: Taking time for your mental health is not selfish - it's essential. 💚

