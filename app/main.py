from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from uuid import uuid4
from app.crawler import crawl_website
from app.cleaner import clean_text
from app.chunker import chunk_text
from app.embeddings import create_embeddings, embed_query
from app.vectordb import store_chunks, search_similar
from app.rag import generate_answer

app = FastAPI()

class CreateBotResponse(BaseModel):
    bot_id: str
    total_chunks: int

class AskResponse(BaseModel):
    answer: str

@app.post("/create-bot", response_model=CreateBotResponse)
def create_bot(url: str = Query(...)):
    bot_id = str(uuid4())
    raw_text = crawl_website(url)
    print(f"[DEBUG] Raw text length: {len(raw_text) if raw_text else 0}")
    cleaned = clean_text(raw_text)
    print(f"[DEBUG] Cleaned text length: {len(cleaned) if cleaned else 0}")
    chunks = chunk_text(cleaned)
    print(f"[DEBUG] Number of chunks: {len(chunks)}")
    if not chunks:
        raise HTTPException(status_code=400, detail="No content found to create bot.")
    embeddings = create_embeddings(chunks)
    print(f"[DEBUG] Embeddings shape: {getattr(embeddings, 'shape', 'N/A')}")
    store_chunks(bot_id, chunks, embeddings)
    print(f"[DEBUG] Stored chunks for bot_id: {bot_id}")
    return {"bot_id": bot_id, "total_chunks": len(chunks)}

@app.post("/ask/{bot_id}", response_model=AskResponse)
def ask_bot(bot_id: str, question: str = Query(...)):
    query_emb = embed_query(question)
    print(f"[DEBUG] Query embedding: {query_emb}")
    chunks = search_similar(bot_id, query_emb)
    print(f"[DEBUG] Retrieved {len(chunks)} similar chunks for bot_id: {bot_id}")
    if not chunks:
        return {"answer": "I don't have information about that in the provided content."}
    answer = generate_answer(question, chunks)
    print(f"[DEBUG] Generated answer: {answer}")
    return {"answer": answer}
