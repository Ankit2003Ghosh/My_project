
import os
from groq import Groq

# Ensure this is set in your .env file
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

def summarize_text(text, query, model="llama-3.3-70b-versatile"):
    """
    Summarizes the given text based on the user's query using Groq.
    """
    try:
        client = Groq(api_key=GROQ_API_KEY)
        
        # Truncate text if it's too long to avoid token limits (rudimentary check)
        # Mixtral has 32k context, so we can be generous, but let's be safe.
        max_chars = 100000 
        if len(text) > max_chars:
            text = text[:max_chars] + "...[truncated]"

        prompt = f"""
        You are a smart assistant capable of summarizing documents.
        
        Document Content:
        {text}
        
        User's Request: {query}
        
        Please provide a detailed summary based on the document and the user's request.
        Structure your response clearly.
        """
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model=model,
        )

        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error gathering summary: {e}"
