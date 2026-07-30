from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
load_dotenv()

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
question_types = {
    "MCQs": "Generate multiple-choice questions from the given text.",
    "Short Answer": "Generate short answer questions from the given text.",
    "Interview": "Generate interview questions from the given text."
}
def question_generator(content,q_type):
       
    response =client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=question_types[q_type],
            temperature=0.4,
            max_output_tokens=2000
        ),
        contents=content
       )
    return response.text

content = "INTRODUCTION ABOUT AI"
q_type="MCQs"
output=question_generator(content,q_type)
print(output)