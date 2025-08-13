import requests
import hashlib
import json

def chunk_text(text: str, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def embed_docs(docs: str) -> list[float]:

    response = requests.post(
        "http://localhost:11434/api/embeddings",
        json={"model":"nomic-embed-text", "prompt": docs}
    )
    response.raise_for_status()
    embedding = response.json()['embedding']
    return embedding

def create_hash(text: str):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()