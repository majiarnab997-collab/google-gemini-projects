"""
Study Assistant

This program uses the Google Gemini API to provide clear and
informative explanations for study-related topics based on
the user's prompt.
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
# Function to generate study-related responses
# -------------------------------------------------------------------
def study_assistant(prompt):
    """
    Generates an AI-powered explanation for the given study topic.

    Args:
        prompt (str): The study topic or question.

    Returns:
        str: The AI-generated explanation.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text


# -------------------------------------------------------------------
# Example Input
# -------------------------------------------------------------------
study_topic = "Explain Generative AI"


# Generate the AI response
study_response = study_assistant(study_topic)

# Display the result
print(study_response)