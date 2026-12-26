
import json
from pathlib import Path

import chromadb

BASE_DIR = Path(__file__).resolve().parents[3]

EMBEDDING_FILE = BASE_DIR / "vector_store" / "embedded_chunks.json"
CHROMA_DIR = BASE_DIR / "vector_store" / "chroma_db"

COLLECTION_NAME = "finbase_knowledge"


def load_embeddings():
    if not EMBEDDING_FILE.exists():
        raise FileNotFoundError(
            f"Embedding file not found: {EMBEDDING_FILE}"
        )

    with open(EMBEDDING_FILE, "r", encoding="utf-8") as file:
        embedded_chunks = json.load(file)

    if not embedded_chunks:
        raise ValueError("No embeddings found.")

    return embedded_chunks


def create_vector_database():
    print("Loading saved embeddings...")
    embedded_chunks = load_embeddings()

    print("Connecting to ChromaDB...")
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    print("Adding embeddings to ChromaDB...")

    batch_size = 100

    for start in range(0, len(embedded_chunks), batch_size):
        batch = embedded_chunks[start:start + batch_size]

        collection.upsert(
            ids=[
                f"{item['metadata']['source']}_"
                f"{item['metadata']['page']}_"
                f"{item['metadata']['chunk_index']}"
                for item in batch
            ],
            documents=[item["text"] for item in batch],
            embeddings=[item["embedding"] for item in batch],
            metadatas=[item["metadata"] for item in batch]
        )

        print(
            f"Stored {min(start + batch_size, len(embedded_chunks))}"
            f"/{len(embedded_chunks)} embeddings"
        )

    print("\n========== VECTOR DATABASE SUMMARY ==========")
    print("Collection:", COLLECTION_NAME)
    print("Total stored vectors:", collection.count())
    print("Storage location:", CHROMA_DIR)

    return collection


if __name__ == "__main__":
    create_vector_database()
