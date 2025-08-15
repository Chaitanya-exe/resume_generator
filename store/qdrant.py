from qdrant_client import QdrantClient
from qdrant_client.http import models
from embeddings.embed import embed_docs, chunk_text, create_hash
import uuid
from collections import defaultdict
from typing import List, Dict

client = QdrantClient(host="localhost", port=6333)

def setup_db():

    if "info_bank" not in [c.name for c in client.get_collections().collections]:
        client.create_collection(
            "info_bank",
            vectors_config=models.VectorParams(
                size=768,
                distance=models.Distance.COSINE
            )
        )
        print(f"✅ Created collection 'info_bank'")
    else:
        print("ℹ️ collection 'info_bank' already exists")

def store_info(type: str, content:str , metadata: dict=None):
    """
    stores one unit of information to the database (skill/project/experience etc...)
    """
    if not type or not content:
        raise ValueError("Record must have a type and content")
    
    combined = content
    if metadata:
        metadata_str = " ".join(f"{k}:{v}" for k, v in metadata.items())
        combined += " " + metadata_str

    # hash neccessary to keep records unique
    content_hash = create_hash(combined)

    # Duplication check
    existing = client.scroll(
        collection_name="info_bank",
        scroll_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="content_hash",
                    match=models.MatchValue(value=content_hash)
                )
            ]
        ),
        limit=1
    )

    if existing[0]:
        print("Record already exists, skipping...")
        return
    
    # Store the data if not duplicate
    print(content)
    embeddings = embed_docs(combined)
    client.upsert(
        collection_name="info_bank",
        points=[
            models.PointStruct(
                id=str(uuid.uuid4()),
                vector=embeddings,
                payload={
                    "type": type,
                    "content": content,
                    "metadata": metadata or {},
                    "content_hash" : content_hash
                }
            )
        ]
    )

    print(f"✅ Record stored in database")

def fetch_relevant_info(query: str, top_k:int = 0):
    embed_query = embed_docs(query)

    if not embed_query:
        raise ValueError("embeddings failed - empty vector")
    
    search_results = client.search(
        collection_name="info_bank",
        query_vector=embed_query,
        limit=30
    )

    results = []

    for res in search_results:
        results.append({
            "score" : res.score,
            "type" : res.payload.get("type"),
            "content" : res.payload.get("content"),
            "metadata" : res.payload.get("metadata")
        })

    return results

def multi_entity_retrieval(entities: Dict) -> List[Dict]:
    results_map = defaultdict(lambda : {"score":0, "record":None, "match_count": 0})

    for category in entities:
        for item in category:
            if isinstance(item, dict):
                query_text = (
                    item.get("name") or
                    item.get("domain") or
                    ""
                )
                related_terms = item.get("related_terms", [])
                if related_terms:
                    query_text += " " + " ".join(related_terms)
            else:
                query_text = str(item)

            if not query_text.strip():
                continue

            embed_query = embed_docs(query_text)

            response = client.search(
                collection_name="info_bank",
                query_vector=embed_query,
                limit=10       
            )

            for res in response:
                pid = res.id
                score = res.score

                if pid not in results_map:
                    results_map[pid]["record"] = res.payload
                
                results_map[pid]["score"] += score
                results_map[pid]["match_count"] += 1
            
    final_results = [
        {
            "id" : pid,
            "final_score": data["score"],
            "matches" : data["match_count"],
            "payload" : data["record"]
        }
        for pid, data in results_map.items()
    ]

    final_results.sort(key=lambda x: x["final_score"], reverse=True)
    return final_results