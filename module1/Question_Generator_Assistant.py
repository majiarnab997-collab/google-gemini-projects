"""
Question Generator Assistant

This program uses the Google Gemini API to generate meaningful
questions from the given content based on a user-provided prompt.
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
# Function to generate questions
# -------------------------------------------------------------------
def generate_questions(prompt):
    """
    Sends a question generation request to the Gemini model.

    Args:
        prompt (str): The prompt containing the source content.

    Returns:
        str: AI-generated questions based on the provided content.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text


# -------------------------------------------------------------------
# Example Input
# -------------------------------------------------------------------
content = """
What is the exact import statement and client initialization line
required by the modern google.genai SDK to authenticate using your
GEMINI_API_KEY?
"""

# Create the prompt for question generation
question_prompt = (
    f"Generate questions from the following content:\n{content}"
)


# Generate questions
generated_questions = generate_questions(question_prompt)

# Display the result
print(generated_questions)