
# Test script for Voice Summarizer Chatbot modules
import os
from dotenv import load_dotenv
load_dotenv()

def test_requirements():
    print("Testing imports...")
    try:
        import PyPDF2
        import pptx
        import reportlab
        print("SUCCESS: Dependencies imported.")
    except ImportError as e:
        print(f"FAILURE: Missing dependency: {e}")
        return

def test_api_keys():
    print("Testing API Keys...")
    groq_key = os.environ.get("GROQ_API_KEY")
    eleven_key = os.environ.get("ELEVEN_API_KEY") # voice_of_the_doctor uses this name
    
    if groq_key:
        print("SUCCESS: GROQ_API_KEY found.")
    else:
        print("WARNING: GROQ_API_KEY not found in env.")

    if eleven_key:
        print("SUCCESS: ELEVEN_API_KEY found.")
    else:
        print("WARNING: ELEVEN_API_KEY not found in env.")

if __name__ == "__main__":
    test_requirements()
    test_api_keys()
    print("Test Complete.")
