
import os
from dotenv import load_dotenv
load_dotenv()
from voice_of_the_doctor import text_to_speech_with_elevenlabs

# Mock a shorter summary first to test auth
short_summary = "This is a test of the specific key."
print("Testing short summary for auth check...")
try:
    text_to_speech_with_elevenlabs(input_text=short_summary, output_filepath="test_short.mp3", play_audio=False)
    print("Short summary success! Auth is good.")
except Exception as e:
    print(f"Short summary failed: {e}")

# Mock a long summary (e.g., 5000 chars)
long_summary = "This is a test sentence. " * 200 
print(f"Testing generation with {len(long_summary)} characters...")

try:
    output_path = "test_long_audio.mp3"
    text_to_speech_with_elevenlabs(input_text=long_summary, output_filepath=output_path, play_audio=False)
    print(f"Success! Audio saved to {output_path}")
except Exception as e:
    print(f"Failed: {e}")
