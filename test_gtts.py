
from voice_of_the_doctor import text_to_speech_with_gtts

# Mock a shorter summary
short_summary = "This is a test of the Google Text to Speech fallback."
print("Testing gTTS...")
try:
    text_to_speech_with_gtts(input_text=short_summary, output_filepath="test_gtts.mp3")
    print("gTTS success!")
except Exception as e:
    print(f"gTTS failed: {e}")
