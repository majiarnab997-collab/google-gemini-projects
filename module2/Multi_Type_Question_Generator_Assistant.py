"""
Question Generator Assistant

This program uses the Google Gemini API to generate different types
of questions (MCQs, Short Answer, or Interview) from the given content
using system instructions.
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
# Question generation instructions
# -------------------------------------------------------------------
question_types = {
    "MCQs": "Generate multiple-choice questions from the given text.",
    "Short Answer": "Generate short answer questions from the given text.",
    "Interview": "Generate interview questions from the given text."
}


# -------------------------------------------------------------------
# Function to generate questions based on the selected question type
# -------------------------------------------------------------------
def question_generator(content, q_type):
    """
    Generates questions from the given content.

    Args:
        content (str): The source content.
        q_type (str): The type of questions to generate
                      ("MCQs", "Short Answer", or "Interview").

    Returns:
        str: The AI-generated questions.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=question_types[q_type],
            temperature=0.4,
            max_output_tokens=2000,
        ),
        contents=content,
    )

    return response.text


# -------------------------------------------------------------------
# Example Input
# -------------------------------------------------------------------
content = "INTRODUCTION ABOUT AI"
q_type = "MCQs"


# Generate questions
output = question_generator(content, q_type)

# Display the result
print(output)