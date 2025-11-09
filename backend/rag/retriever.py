from qdrant_client import QdrantClient
from backend.rag.embeddings import embed_text
import os

client = QdrantClient(url=os.getenv("QDRANT_URL"))

def search_documents(query: str, limit: int = 5):
    query_vector = embed_text(query)
    results = client.search(
        collection_name="customs_docs",
        query_vector=query_vector,
        limit=limit
    )
    return [hit.payload for hit in results]
