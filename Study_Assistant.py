from google import genai
from dotenv import load_dotenv
import os

# Load environment variables from the .env file
load_dotenv()

# Initialize the Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def study_assistant(prompt):
    """
    Sends a study-related prompt to the Gemini model
    and returns the generated response.
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response


# Study topic
study_topic = "Explain Generative AI"

# Get the AI response
result = study_assistant(study_topic)

# Display the response
print(result.text)