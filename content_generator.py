import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class ContentGenerator:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def generate_script(self, text_chunk):
        """Generates a reel script from a text chunk."""
        prompt = f"""
        You are an expert social media content creator. 
        Analyze the following text from a book and extract one powerful, interesting, or motivational concept/quote.
        Create a short script for an Instagram Reel.

        Text:
        {text_chunk[:4000]}  # Limit context to avoid token limits if chunk is too large

        Output MUST be valid JSON with the following keys:
        - "quote": The main text to be spoken/displayed (max 30 words).
        - "hook": A catchy 3-5 word title for the video.
        - "caption": An engaging caption for the post with hashtags.
        - "keywords": A list of 3 visual keywords to search for background videos/images (e.g., "sunset", "reading", "forest").

        JSON Output:
        """
        
        try:
            if os.getenv("GEMINI_API_KEY") == "your_api_key_here":
                raise ValueError("Invalid API Key")
                
            response = self.model.generate_content(prompt)
            # Clean up potential markdown code blocks in response
            text_response = response.text.replace('```json', '').replace('```', '').strip()
            return json.loads(text_response)
        except Exception as e:
            print(f"Error generating content: {e}")
            print("⚠️ USING MOCK DATA (Set GEMINI_API_KEY in .env to use real AI) ⚠️")
            return {
                "quote": "This is a fallback quote because the AI generation failed. Please check your API key.",
                "hook": "Check API Key",
                "caption": "Automation test #python #coding",
                "keywords": ["technology", "error", "computer"]
            }

if __name__ == "__main__":
    # Test (requires .env)
    try:
        gen = ContentGenerator()
        print(gen.generate_script("The only way to do great work is to love what you do."))
    except Exception as e:
        print(e)
