import os
from dotenv import load_dotenv
from google import genai


load_dotenv()


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_answer(question, chunks):
    """
    Generate an answer strictly from retrieved chunks using Gemini.
    """

    
    context = "\n\n".join(chunks)

    
    prompt = f"""
You are a Q&A support bot.

Answer the user's question ONLY using the information provided in the context below.

If the answer is NOT present in the context, respond EXACTLY with:
"I don't have information about that in the provided content."

Do NOT use outside knowledge.

---------------------
Context:
{context}
---------------------

Question: {question}
Answer:
"""

    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    answer = response.text.strip()

    
    if not answer or "I don't have information" in answer:
        return "I don't have information about that in the provided content."

    return answer
