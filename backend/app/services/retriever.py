
import os
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Project paths
BASE_DIR = Path(__file__).resolve().parents[3]
CHROMA_DIR = BASE_DIR / "vector_store" / "chroma_db"

# Load Gemini API key
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Gemini configuration
MODEL_NAME = "gemini-embedding-001"
COLLECTION_NAME = "finbase_knowledge"
TOP_K = 4

client = genai.Client(api_key=API_KEY)


def generate_query_embedding(question):
    """Convert the customer's question into a vector."""

    response = client.models.embed_content(
        model=MODEL_NAME,
        contents=question,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=768
        )
    )

    return response.embeddings[0].values


def retrieve_documents(question, top_k=TOP_K):
    """Retrieve the most relevant document chunks."""

    # Connect to persistent ChromaDB
    chroma_client = chromadb.PersistentClient(
        path=str(CHROMA_DIR)
    )

    collection = chroma_client.get_collection(
        name=COLLECTION_NAME
    )

    # Generate query embedding
    query_embedding = generate_query_embedding(question)

    # Search the vector database
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_documents = []

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        retrieved_documents.append({
            "text": document,
            "source": metadata["source"],
            "page": metadata["page"],
            "chunk_index": metadata["chunk_index"],
            "distance": distance
        })

    return retrieved_documents


if __name__ == "__main__":

    question = "How can a customer check the status of a UPI refund?"

    print("\nCustomer question:", question)
    print("\nSearching relevant documents...\n")

    documents = retrieve_documents(question)

    for index, document in enumerate(documents, start=1):
        print(f"\n--- Result {index} ---")
        print("Source:", document["source"])
        print("Page:", document["page"])
        print("Distance:", document["distance"])
        print("Content:", document["text"][:500])
