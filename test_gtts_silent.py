
from voice_of_the_doctor import text_to_speech_with_gtts
import os

print("Testing gTTS with play_audio=False...")
output_path = "test_gtts_silent.mp3"
if os.path.exists(output_path):
    os.remove(output_path)

try:
    text_to_speech_with_gtts(input_text="Silent test", output_filepath=output_path, play_audio=False)
    if os.path.exists(output_path):
        print("Success! Audio file created without playback.")
    else:
        print("Failed: Audio file not created.")
except Exception as e:
    print(f"Failed with error: {e}")
