import chromadb
from chromadb.config import Settings
import numpy as np

CHROMA_PATH = "data/chroma"

client = chromadb.PersistentClient(path=CHROMA_PATH)


def get_collection(bot_id):
    return client.get_or_create_collection(name=bot_id)


def store_chunks(bot_id, chunks, embeddings):
    collection = get_collection(bot_id)
    ids = [f"doc_{i}" for i in range(len(chunks))]
    collection.add(documents=chunks, embeddings=embeddings.tolist(), ids=ids)


def search_similar(bot_id, query_embedding, top_k=5):
    collection = get_collection(bot_id)
    results = collection.query(query_embeddings=[query_embedding.tolist()], n_results=top_k)
    docs = []
    for doc, dist in zip(results['documents'][0], results['distances'][0]):
        if dist < 1.2:
            docs.append(doc)
    return docs
