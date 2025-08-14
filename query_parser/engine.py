from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv('API_KEY')

ai_client = genai.Client(api_key=api_key)

def structured_output(query: str):
    template="""
    {
    "type: // type of the requirement (skill, experience etc...),
    "content": // actual name of the requirement,
    "metadata": // an object containing suitable field related the to the type of the requirement
    }
    """

    prompt=f"""
    Convert this job description into a more structure JSON schema which can be directly used in ATS systems and extract the technical and experience related requirements only not the soft skill or the personality requirements. Only give the JSON schema as a output. Breakdown the entities into the following example schema {template}\nHere is the job description\n{query}
    """

    response = ai_client.models.generate_content(
        model="gemini-2.0-flash-lite",
        contents=prompt
    )
    print(response.text)
    return response.text