from dotenv import load_dotenv
import os
import numpy as np
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print("GEMINI KEY:", api_key)
client = genai.Client(api_key=api_key, vertexai=False)


def create_embeddings(chunks):
    embeddings = []
    for chunk in chunks:
        resp = client.models.embed_content(
            model="text-embedding-004",
            contents=chunk
        )
        emb = resp.embeddings[0].values
        embeddings.append(emb)
    return np.array(embeddings, dtype=np.float32)


def embed_query(query):
    resp = client.models.embed_content(
        model="text-embedding-004",
        contents=query
    )
    emb = resp.embeddings[0].values
    return np.array(emb, dtype=np.float32)
