"""
Persona-Based Tone Modifier Assistant

This program uses the Google Gemini API to rewrite a given sentence
in different tones (Formal or Casual) using system instructions.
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
# Tone instructions
# -------------------------------------------------------------------
tones = {
    "Formal": "Rewrite the given text in a formal tone.",
    "Casual": "Rewrite the given text in a casual tone."
}


# -------------------------------------------------------------------
# Function to rewrite text in the selected tone
# -------------------------------------------------------------------
def study_assistant(sentence, tone):
    """
    Rewrites the given sentence using the selected tone.

    Args:
        sentence (str): The input sentence.
        tone (str): The desired tone ("Formal" or "Casual").

    Returns:
        str: The rewritten sentence.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=tones[tone],
            temperature=0.3,
            max_output_tokens=2000,
        ),
        contents=sentence,
    )

    return response.text


# -------------------------------------------------------------------
# Example Input
# -------------------------------------------------------------------
sentence = "Artificial intelligence is changing the world."
tone = "Formal"


# Generate the rewritten sentence
output = study_assistant(sentence, tone)

# Display the result
print(output)