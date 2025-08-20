from google import genai
from google.genai import types
from dotenv import load_dotenv
import pathlib
import re
import os

load_dotenv()

api_key = os.getenv('API_KEY')

class StructuredOutput:

    def __init__(self):
        self.client = genai.Client(api_key=api_key)
        self.prompt = """
        Extract the professional information from this resume file.
        Return only JSON without markdown fences like ```json {...}``` in the following schema:

        {
            "personal_information" : { // an object containing personal info }
            "skills": [ "..." ],
            "experience": [ { "role": "...", "company": "...", "description": "..." } ],
            "projects": [ { "title": "...", "description": "..." } ],
            "education": [ { "degree": "...", "institution": "..." } ],
            "certifications": [ "..." ]
        }    
        """
    
    def json_output(self, filepath):
        try:
            filepath = pathlib.Path(filepath)
            client = self.client

            response = client.models.generate_content(
                model="gemini-2.0-flash-lite",
                contents=[
                    types.Part.from_bytes(
                        data=filepath.read_bytes(),
                        mime_type='application/pdf'
                    ),
                    self.prompt
                ]
            )
            clean_output = self.clean_json_text(response.text)
            return clean_output
        except Exception as e:
            print(f"some error occured while parsing: {e}")
            return None
    
    def clean_json_text(self, raw_text: str) -> str:
        """
        Cleans LLM responses by removing markdown code fences (```json ... ```).
        """
        # Remove triple backticks and optional 'json' hints
        cleaned = re.sub(r"^```(?:json)?|```$", "", raw_text.strip(), flags=re.MULTILINE)
        return cleaned.strip()
