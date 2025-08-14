from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv('API_KEY')

ai_client = genai.Client(api_key=api_key)

def structured_output(query: str):
    template = """
        {
            "skills": [
                {
                    "name": "string", 
                    "related_terms": ["string", "string"] // synonyms or related technologies for better search matching
                }
            ],
            "experience": [
                {
                    "domain": "string", // field or industry (e.g., 'AI model development', 'Full Stack Web Development')
                    "description": "string", // what type of work or outcomes are expected
                    "related_terms": ["string", "string"] // tools, frameworks, or techniques used in this experience
                }
            ],
            "tools": [
                {
                    "name": "string", 
                    "related_terms": ["string", "string"] // alternative names or versions of the tool
                }
            ]
        }
    """

    prompt = f"""
    You are an expert technical recruiter and semantic search optimizer. 
    Your task is to **extract ONLY technical skills, tools, and domain-specific experience** from the job description below 
    and return them in a structured JSON format that can be directly used for matching against a professional info database.

    Rules for extraction:
    - DO NOT include soft skills, personality traits, or generic corporate jargon.
    - Group items into three categories: "skills", "experience", and "tools".
    - For each entry, also include **related_terms** with:
        - Synonyms
        - Common abbreviations
        - Related frameworks, libraries, or technologies
    - Normalize names to their **most common form** (e.g., 'Python' instead of 'Python 3.10').
    - Break down multi-part requirements into individual items for maximum matching flexibility.
    - If a job description uses vague phrases, infer the most likely technical meaning based on industry norms.

    Output requirements:
    - The JSON must strictly follow this template:
    {template}
    - No additional commentary or text outside the JSON.

    Here is the job description:
    {query}
    """


    response = ai_client.models.generate_content(
        model="gemini-2.0-flash-lite",
        contents=prompt
    )
    print(response.text)
    return response.text