from store.qdrant import setup_db, store_info, fetch_relevant_info
import json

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
    We are looking for a Backend Developer skilled in Rust, PostgreSQL, 
    and building scalable APIs. Experience with microservices is a plus.
    """
    relevant_info = fetch_relevant_info(job_desc)

    for item in relevant_info:
        print(f"type: {item["type"]}\ncontent: {item["content"]}\nmetadata: {item["metadata"]}") 
        print("\n\n")
        




if __name__ == "__main__":
    main()
