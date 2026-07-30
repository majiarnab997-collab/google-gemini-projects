from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
languages = {
    "Hindi": "Translate the following text into Hindi.",
    "Telugu": "Translate the following text into Telugu.",
    "French": "Translate the following text into French."
}
def Multi_language_translator_assistant(question,select_language):
       
    response =client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=languages[select_language],
            temperature=0.3,
            max_output_tokens=2000
        ),
        contents=question
       )
    return response.text

question="i am arnab Maji"
select_language="Hindi"
output=Multi_language_translator_assistant(question,select_language)
print(output)