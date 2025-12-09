import google.generativeai as genai
from datetime import datetime
from core.config import Config

def fetch_from_api():
    """
    Fetches a single AI-generated text record from Gemini 2.5 Flash.
    """

    # Configure Gemini with API key
    genai.configure(api_key=Config.GEMINI_API_KEY)

    try:
        # Use Gemini 2.5 Flash model (correct model name)
        model = genai.GenerativeModel("models/gemini-2.5-flash")

        prompt = "Give me a unique short motivational line for programmers."

        # Generate text
        response = model.generate_content(prompt)

        # Extract text safely
        text = response.text if hasattr(response, "text") else str(response)

        return {
            "source": "gemini_2_5_flash",
            "text": text,
            "created_at": datetime.utcnow().isoformat()
        }

    except Exception as e:
        # Useful for debugging in ETL
        return {
            "source": "gemini_2_5_flash_error",
            "text": f"Gemini API Error: {str(e)}",
            "created_at": datetime.utcnow().isoformat()
        }
