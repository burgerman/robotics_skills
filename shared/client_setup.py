import os
from google import genai
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")

def google_client_setup() -> Client:
    if not GOOGLE_API_KEY:
        raise ValueError("GOOGLE_API_KEY not found in environment variables. Please check your .env file.")
    client = genai.Client(api_key=GOOGLE_API_KEY)
    return client