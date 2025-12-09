import os
from datetime import datetime

from google import generativeai as genai

from core.config import Config

API_KEY = Config.GEMINI_API_KEY or os.getenv("GEMINI_API_KEY", "")

if API_KEY:
    genai.configure(api_key=API_KEY)

MODEL_NAME = "models/gemini-2.5-flash"


def fetch_from_api() -> dict:
    """
    Call Gemini API and return a UnifiedRecord-compatible dict.
    """
    now = datetime.utcnow()
    prompt = (
        "Give 3 short, unique motivational one-liners for programmers. "
        "Return them as plain text, no markdown bullets."
    )

    if not API_KEY:
        return {
            "source": "gemini_2_5_flash_error",
            "text": "Gemini API key not configured.",
            "created_at": now,
        }

    try:
        model = genai.GenerativeModel(MODEL_NAME)
        resp = model.generate_content(prompt)
        text = resp.text.strip() if hasattr(resp, "text") else str(resp)
        return {
            "source": "gemini_2_5_flash",
            "text": text,
            "created_at": now,
        }
    except Exception as e:
        return {
            "source": "gemini_2_5_flash_error",
            "text": f"Gemini API Error: {e}",
            "created_at": now,
        }
