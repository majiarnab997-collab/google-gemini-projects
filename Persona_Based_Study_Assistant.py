"""
Persona-Based Study Assistant

This program uses the Google Gemini API to answer a given question
in different personalities (Friendly or Academic) using system instructions.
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
# Personality instructions
# -------------------------------------------------------------------
personalities = {
    "Friendly": "Respond in a friendly and conversational tone.",
    "Academic": "Respond in a formal, academic, and educational tone."
}


# -------------------------------------------------------------------
# Function to generate a response based on the selected personality
# -------------------------------------------------------------------
def study_assistant(question, persona):
    """
    Generates an AI response using the selected personality.

    Args:
        question (str): The user's question.
        persona (str): The desired personality ("Friendly" or "Academic").

    Returns:
        str: The AI-generated response.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=personalities[persona],
            temperature=0.4,
            max_output_tokens=1000,
        ),
        contents=question,
    )

    return response.text


# -------------------------------------------------------------------
# Example Input
# -------------------------------------------------------------------
question = "What is AI?"
persona = "Friendly"


# Generate the response
output = study_assistant(question, persona)

# Display the result
print(output)