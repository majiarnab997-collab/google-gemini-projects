"""
Multi-Language Translator Assistant

This program uses the Google Gemini API to translate a given text
into different languages (Hindi, Telugu, or French) using
system instructions.
"""

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# -------------------------------------------------------------------
# Load environment variables
# -------------------------------------------------------------------
load_dotenv()

# Retrieve the Gemini API key from the .env file
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize the Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


# -------------------------------------------------------------------
# Translation instructions
# -------------------------------------------------------------------
languages = {
    "Hindi": "Translate the following text into Hindi.",
    "Telugu": "Translate the following text into Telugu.",
    "French": "Translate the following text into French."
}


# -------------------------------------------------------------------
# Function to translate text into the selected language
# -------------------------------------------------------------------
def multi_language_translator_assistant(question, select_language):
    """
    Translates the given text into the selected language.

    Args:
        question (str): The text to be translated.
        select_language (str): The target language
            ("Hindi", "Telugu", or "French").

    Returns:
        str: The translated text.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=languages[select_language],
            temperature=0.3,
            max_output_tokens=2000,
        ),
        contents=question,
    )

    return response.text


# -------------------------------------------------------------------
# Example Input
# -------------------------------------------------------------------
question = "I am Arnab Maji"
select_language = "Hindi"


# Generate the translated text
output = multi_language_translator_assistant(question, select_language)

# Display the result
print(output)