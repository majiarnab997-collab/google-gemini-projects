from google import genai
from dotenv import load_dotenv
import os

# Load environment variables from the .env file
load_dotenv()

# Initialize the Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def modify_tone(prompt):
    """
    Sends a text prompt to the Gemini model
    and returns the response with the requested tone.
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response


# Prompt to convert the text into a formal tone
tone_prompt = "Translate its tone to formal: 'Knowledge is power.'"

# Generate the response
result = modify_tone(tone_prompt)

# Display the modified text
print(result.text)