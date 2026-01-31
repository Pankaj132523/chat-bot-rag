
# 🧠 RAG Q&A Support Bot (Gemini + Chroma + FastAPI)

This project implements a **Retrieval Augmented Generation (RAG)** based Q&A Support Bot.

The bot can:

1. Crawl any website
2. Clean and chunk the content
3. Generate embeddings using **Gemini**
4. Store embeddings in **ChromaDB**
5. Answer user questions **strictly from the crawled content**

This project is built **without LangChain/LangGraph** to understand the full RAG pipeline manually.

---

## ⚙️ Tech Stack

- **FastAPI** – API server
- **requests + BeautifulSoup** – Web crawling
- **Regex** – Text cleaning
- **Manual word-based chunking** with overlap
- **Gemini (`google-genai` SDK)** – Embeddings + Answer generation
- **ChromaDB** – Vector database
- **python-dotenv** – Environment variables

---

## 📁 Project Structure

```
rag-support-bot/
 ├── app/
 │   ├── main.py
 │   ├── crawler.py
 │   ├── cleaner.py
 │   ├── chunker.py
 │   ├── embeddings.py
 │   ├── vectordb.py
 │   └── rag.py
 ├── data/chroma/
 ├── .env
 ├── requirements.txt
 └── README.md
```

---

## 🔑 Prerequisites

- Python **3.10+**
- Gemini API Key from: https://aistudio.google.com/app/apikey

---

## 🧪 Setup & Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Pankaj132523/chat-bot-rag.git
cd chat-bot-rag
```

### 2️⃣ Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Create `.env` file

Create a file named `.env` in the project root:

```
GEMINI_API_KEY=your_api_key_here
```

---

## ▶️ Run the server

```bash
uvicorn app.main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## 🚀 API Usage

### ✅ Create a bot from a website

```
POST /create-bot?url=https://example.com
```

Response:

```json
{
  "bot_id": "uuid",
  "total_chunks": 120
}
```

### ✅ Ask questions to that bot

```
POST /ask/{bot_id}?question=Your question here
```

If the answer is not present in the content:

```
"I don't have information about that in the provided content."
```

---

## 🧠 RAG Flow Implemented

1. Crawl website pages
2. Extract meaningful text
3. Clean text
4. Chunk text with overlap
5. Generate embeddings using `text-embedding-004`
6. Store vectors in Chroma collection (per bot_id)
7. Retrieve top chunks using similarity search
8. Generate answer using `gemini-2.5-flash`

---

## 📦 requirements.txt

```
fastapi
uvicorn
requests
beautifulsoup4
chromadb
numpy
python-dotenv
google-genai
```

---

## 👨‍💻 Author

**Pankaj Sharma**
