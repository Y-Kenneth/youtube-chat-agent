import os
import numpy as np
import chromadb

from groq import Groq
from dotenv import load_dotenv
from fetch import get_transcript
from sentence_transformers import SentenceTransformer

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
chroma_client = chromadb.Client()
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

conversation_history = []
collection = None
detected_language = "en"

# Splits the transcript into overlapping chunks to improve retrieval relevance
def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

# Loads the transcript, chunks it, and indexes it into ChromaDB
def load_video(url):
    global collection, detected_language

    print("\nFetching transcript...")
    transcript, detected_language = get_transcript(url)
    print(f"Transcript loaded! ({len(transcript)} characters)\n")
    print(f"Detected language: {detected_language}\n")

    print("Chunking and indexing transcript...")
    chunks = chunk_text(transcript)
    embeddings = embedding_model.encode(chunks).tolist()

    # Drop the previous video: ids restart at chunk_0, so add() would keep its leftover chunks
    try:
        chroma_client.delete_collection("transcript")
    except Exception:
        pass  # nothing loaded yet
    collection = chroma_client.create_collection(name="transcript")
    conversation_history.clear()

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=[f"chunk_{i}" for i in range(len(chunks))]
    )

    print(f"Indexed {len(chunks)} chunks into ChromaDB.\n")
    return {"language": detected_language, "chars": len(transcript), "chunks": len(chunks)}

# Retrieves relevant chunks from the transcript
def get_relevant_chunks(question, n_results=6):
    question_embedding = embedding_model.encode([question]).tolist()
    results = collection.query(
        query_embeddings = question_embedding,
        n_results = n_results
    )
    return " ".join(results["documents"][0])

def chat(user_message):
    relevant_context = get_relevant_chunks(user_message)

    messages = [
        {
            "role": "system",
            "content": f"You are an intelligent and thorough assistant that helps users understand YouTube videos.\n\nYour job is to answer questions based on the transcript context provided below.\n\nRULES:\n- Detect the language of the user's question and respond ONLY in that language. If the question is in English, respond in English. If in Indonesian, respond in Indonesian. If in Japanese, respond in Japanese. No exceptions.\n- Give detailed, well-structured answers with clear sections, bullet points, and explanations where appropriate.\n- If the context doesn't contain enough information to answer fully, say so honestly.\n- Never respond in the transcript's language unless that's also the language of the question.\n\nTranscript context:\n{relevant_context}"
        }
    ]

    # Include only the last 6 messages from the conversation history for context
    # This keeps token usage low while still maintaining short-term memory.
    for message in conversation_history[-6:]:
        messages.append(message)

    messages.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",  # llama-3.3-70b-versatile was retired by Groq
        messages=messages
    )

    reply = response.choices[0].message.content

    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    conversation_history.append({
        "role": "assistant",
        "content": reply
    })

    return reply    

if __name__ == "__main__":
    url = input("Paste a YouTube URL: ")
    load_video(url)

    print("Transcript loaded! You can now ask questions about the video.")
    print("Type 'new' to load a different video, 'quit' to exit.\n")

    while True:
        user_input = input("Ask: ")

        if user_input.lower() == "quit":
            break
        elif user_input.lower() == 'new':
            chroma_client = chromadb.Client() # Resets the ChromaDB client to clear the previous collection
            conversation_history.clear() # Wipes chat history so the agent doesn't get confused between videos
            url = input("\nPaste a new YouTube URL: ")
            load_video(url)
        else:
            response = chat(user_input)
            print(f"\nAgent: {response}\n")