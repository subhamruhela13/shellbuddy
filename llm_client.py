"""
This module interacts with the Google Gemini API.
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# IMPORTANT: Set your Google API key in a .env file.
# GOOGLE_API_KEY="YOUR_API_KEY"

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Create the model
generation_config = {
  "temperature": 1,
  "top_p": 0.95,
  "top_k": 64,
  "max_output_tokens": 8192,
  "response_mime_type": "text/plain",
}

model = genai.GenerativeModel(
  model_name="gemini-2.5-flash",
  generation_config=generation_config,
)

def get_llm_response(prompt):
    """
    Sends a prompt to the LLM and returns the response.

    Args:
        prompt (str): The prompt to send to the LLM.

    Returns:
        str: The LLM's response.
    """
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"An error occurred with the LLM: {e}"
