from store.qdrant import setup_db, store_info, fetch_relevant_info
import json

def main():
    print("Hello from personalised-resume-generator!")
    setup_db()
    
    with open("info.json", "r", encoding='utf-8') as file:
        data = json.load(file)
        for item in data:
            store_info(item["type"], item["content"], item["metadata"])
            print(f"stored {item["type"]} : {item["content"]}")
        print("All items stored successfully")
    
    job_desc = """
    Build and fine-tune AI models for computer vision, speech recognition, and retrieval-augmented generation (RAG).
    Implement and integrate YOLO-based object detection pipelines for real-time use cases.
    Work on data labeling using Roboflow or similar annotation tools to create high-quality datasets.
    Experiment with and deploy speech-to-text or related audio processing models.
    Assist in developing RAG-based systems for intelligent document search and conversational AI.
    Collaborate with full-stack engineers to integrate AI models into MERN stack applications.
    Research, prototype, and optimize AI pipelines for performance, scalability, and accuracy.

    Strong Python programming skills.
    Experience working with MERN stack (MongoDB, Express, React, Node.js).
    Hands-on experience with YOLO object detection models.
    Familiarity with data labeling tools like Roboflow or equivalent.
    Knowledge of speech-to-text models (e.g., Whisper, Google STT, or similar).
    Exposure to RAG pipelines using vector databases and LLMs.
    Ability to work in a startup-style environment: proactive, fast learner, and adaptable
    """
    relevant_info = fetch_relevant_info(job_desc)

    for item in relevant_info:
        print(f"score: {item["score"]}\ntype: {item["type"]}\ncontent: {item["content"]}\nmetadata: {item["metadata"]}") 
        print("\n\n")
        




if __name__ == "__main__":
    main()
