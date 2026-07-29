from google import genai
from dotenv import load_dotenv
import os

# Load environment variables from the .env file
load_dotenv()

# Create the Gemini client using the API key
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def translate_text(prompt):
    """
    Sends a translation request to the Gemini model
    and returns the generated response.
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response


# Translation request
translation_prompt = "Translate the following text into Spanish: What is my name?"

# Get the translated result
result = translate_text(translation_prompt)

# Print the translated text
print(result.text)