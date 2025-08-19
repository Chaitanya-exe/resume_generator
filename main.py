from store.qdrant import setup_db, store_info, fetch_relevant_info, multi_entity_retrieval
import json
from query_parser.engine import StructuredOutput
import os

ROOT_PATH = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(ROOT_PATH, "","sample" , "resume.pdf")

def main():
    print("Hello from personalised-resume-generator!")
    parser = StructuredOutput()

    print(parser.json_output(FILE))
    
      




if __name__ == "__main__":
    main()
