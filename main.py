from store.qdrant import setup_db, store_info, fetch_relevant_info, multi_entity_retrieval
import json
from query_parser.engine import structured_output

def main():
    print("Hello from personalised-resume-generator!")
    setup_db()
    
    # with open("info.json", "r", encoding='utf-8') as file:
    #     data = json.load(file)
    #     for item in data:
    #         store_info(item["type"], item["content"], item["metadata"])
    #         print(f"stored {item["type"]} : {item["content"]}")
    #     print("All items stored successfully")
    
    job_desc = """
    Proven experience of 2-5 years as a Backend Developer, from a product background, preferably in a social media or consumer-facing platform 
    Expertise in back-end development with programming languages such as Node.js. GraphQL is a plus.
    Experience writing unit, integration, and end-to-end (E2E) tests to ensure code quality and system reliability
    Hands-on experience using AI tools like Claude, Gemini, or GitHub Copilot to assist in coding, debugging, and accelerating development 
    Strong knowledge of database systems like PostgreSQL, NoSQL, Redis and experience in optimizing database queries. 
    Experience integrating third-party APIs and working with external service providers. 
    Experience with AWS/GCP and Kubernetes/Docker. 
    Familiarity with real-time data processing technologies such as Kafka, Apache Storm, Apache Flink, or Amazon Kinesis is a plus,
    Understanding of security best practices and data protection measures. 
    Strong problem-solving skills, attention to detail, and ability to work in a fast-paced environment. 
    Excellent communication and collaboration skills, with a passion for teamwork and innovation.
    Frontend development experience is a plus, especially with frameworks such as Flutter (for mobile apps) and Next.js (for web apps)
    """
    structured_query = structured_output(job_desc)

    results = multi_entity_retrieval(structured_query)

    for item in results:
        print(item)
        print("\n\n")
    print(f"total results: {len(results)}")
    # relevant_info = fetch_relevant_info(structured_query)


    # for item in relevant_info:
    #     print(f"score: {item["score"]}\ntype: {item["type"]}\ncontent: {item["content"]}\nmetadata: {item["metadata"]}") 
    #     print("\n\n")
      




if __name__ == "__main__":
    main()
