from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create the Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_questions(prompt):
    """
    Sends the given prompt to the Gemini model
    and returns the generated response.
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response


# Content from which questions will be generated
content = """
What is the exact import statement and client initialization line required by the modern google.genai SDK to authenticate using your GEMINI_API_KEY?
"""

# Prepare the prompt for Gemini
prompt = f"Generate questions from the following content:\n{content}"

# Generate questions
result = generate_questions(prompt)

# Display the generated questions
print(result.text)