
import os
from dotenv import load_dotenv

from google import genai

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# Gemini model
model = "gemini-3.5-flash-lite"

# Initialize Gemini client
client = genai.Client(api_key=api_key)
