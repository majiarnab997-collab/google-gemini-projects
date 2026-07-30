"""
Tone Modifier Assistant

This program uses the Google Gemini API to rewrite a given text
in a different tone based on the user's prompt.
"""

import os

from dotenv import load_dotenv
from google import genai


# -------------------------------------------------------------------
# Load environment variables
# -------------------------------------------------------------------
load_dotenv()

# Retrieve the Gemini API key from the .env file
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize the Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


# -------------------------------------------------------------------
# Function to modify the tone of the given text
# -------------------------------------------------------------------
def modify_tone(prompt):
    """
    Rewrites the given text in the requested tone.

    Args:
        prompt (str): The instruction containing the target tone
                      and the input text.

    Returns:
        str: The AI-generated text with the modified tone.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text


# -------------------------------------------------------------------
# Example Input
# -------------------------------------------------------------------
tone_prompt = "Translate its tone to formal: 'Knowledge is power.'"


# Generate the modified text
modified_text = modify_tone(tone_prompt)

# Display the result
print(modified_text)