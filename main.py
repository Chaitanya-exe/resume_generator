from store.qdrant import setup_db, store_info, fetch_relevant_info, multi_entity_retrieval
import json
from query_parser.engine import StructuredOutput
import os
import requests

ROOT_PATH = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(ROOT_PATH, "sample", "resume2.pdf")

def main():
    print("Hello from personalised-resume-generator!")
    parser = StructuredOutput()

    json_info = parser.json_output(FILE)
    print(json_info)
    parsed_info = json.loads(json_info)
    response = requests.post(
        url="http://localhost:8000/generate",
        json=parsed_info
    )
    print(response.content.decode('utf-8'))

    


if __name__ == "__main__":
    main()
