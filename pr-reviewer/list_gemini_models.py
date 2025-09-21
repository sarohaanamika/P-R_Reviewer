import os
from dotenv import load_dotenv
import google.generativeai as genai

def list_gemini_models():
    load_dotenv()
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    if not gemini_api_key:
        print("Error: GEMINI_API_KEY not found in .env file.")
        return
    genai.configure(api_key=gemini_api_key)
    print("Available Gemini models:")
    for model in genai.list_models():
        print(f"- {model.name} (supported methods: {model.supported_generation_methods})")

if __name__ == "__main__":
    list_gemini_models()
