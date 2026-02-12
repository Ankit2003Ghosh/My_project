# if you dont use pipenv uncomment the following:
from dotenv import load_dotenv
load_dotenv()

import os
import gradio as gr
from file_processing import read_file
from document_generator import create_pdf, create_ppt
from summarizer_brain import summarize_text
from voice_of_the_patient import transcribe_with_groq
from voice_of_the_doctor import text_to_speech_with_elevenlabs

def process_inputs(audio_filepath, file_path, output_format, voice):
    # 1. Transcribe Audio
    speech_text = ""
    if audio_filepath:
        try:
            speech_text = transcribe_with_groq(GROQ_API_KEY=os.environ.get("GROQ_API_KEY"), 
                                               audio_filepath=audio_filepath,
                                               stt_model="whisper-large-v3")
        except Exception as e:
            speech_text = f"Error transcribing audio: {e}"
    
    if not speech_text:
        speech_text = "Summarize this document."

    # 2. Read File
    if file_path:
        file_content = read_file(file_path)
        if file_content is None:
            return speech_text, "Error reading file.", None, None
    else:
        return speech_text, "Please upload a file to summarize.", None, None

    # 3. Summarize
    summary = summarize_text(file_content, speech_text)

    # 4. Generate Output Document
    output_file = None
    if output_format == "PDF":
        output_file = create_pdf(summary, filename="summary.pdf")
    elif output_format == "PPT":
        output_file = create_ppt(summary, filename="summary.pptx")
    
    # 5. Voice Response
    # Generate a brief voice response
    audio_response_path = "summary_audio.mp3"
    try:
        # Try ElevenLabs first
        text_to_speech_with_elevenlabs(input_text=summary, output_filepath=audio_response_path, voice=voice, play_audio=False)
    except Exception as e:
        print(f"Error generating audio with ElevenLabs: {e}. Falling back to gTTS.")
        try:
             from voice_of_the_doctor import text_to_speech_with_gtts
             text_to_speech_with_gtts(input_text=summary, output_filepath=audio_response_path, play_audio=False)
        except Exception as e2:
             print(f"Error generating audio with gTTS: {e2}")
             audio_response_path = None

    return speech_text, summary, output_file, audio_response_path

# Create the interface
iface = gr.Interface(
    fn=process_inputs,
    inputs=[
        gr.Audio(sources=["microphone"], type="filepath", label="Voice Command"),
        gr.File(label="Upload Document (PDF/TXT)", type="filepath"),
        gr.Radio(["PDF", "PPT"], label="Output Format", value="PDF"),
        gr.Dropdown(["Aria", "Rachel", "Domi", "Bella", "Antoni", "Elli", "Josh", "Arnold", "Adam", "Sam"], label="Voice Selection", value="Aria")
    ],
    outputs=[
        gr.Textbox(label="Transcribed Command"),
        gr.Textbox(label="Summary"),
        gr.File(label="Download Generated Document"),
        gr.Audio(label="Audio Response", autoplay=True)
    ],
    title="Voice Summarizer Chatbot",
    description="Upload a document and use your voice to ask for a summary. You can download the result as PDF or PPT."
)

if __name__ == "__main__":
    iface.launch(debug=True, inbrowser=True)