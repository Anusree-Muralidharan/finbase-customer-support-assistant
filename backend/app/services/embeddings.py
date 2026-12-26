
import os
import time
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError

from chunking import create_document_chunks
from document_loader import load_pdf_documents


# =====================================
# 1. PROJECT CONFIGURATION
# =====================================

BASE_DIR = Path(__file__).resolve().parents[3]

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

MODEL_NAME = "gemini-embedding-001"

BATCH_SIZE = 20

EMBEDDING_FILE = (
    BASE_DIR / "vector_store" / "embedded_chunks.json"
)


# =====================================
# 2. CONNECT TO GEMINI
# =====================================

client = genai.Client(api_key=API_KEY)


# =====================================
# 3. LOAD PREVIOUSLY SAVED EMBEDDINGS
# =====================================

def load_saved_embeddings():

    if EMBEDDING_FILE.exists():

        with open(
            EMBEDDING_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            saved_chunks = json.load(file)

        print("Previously saved embeddings:", len(saved_chunks))

        return saved_chunks

    return []


# =====================================
# 4. SAVE EMBEDDINGS
# =====================================

def save_embeddings(embedded_chunks):

    EMBEDDING_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary_file = EMBEDDING_FILE.with_suffix(".tmp")

    with open(
        temporary_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(embedded_chunks, file)

    # Replace the old file only after saving succeeds
    temporary_file.replace(EMBEDDING_FILE)

    print("Embeddings saved successfully!")


# =====================================
# 5. GENERATE REMAINING EMBEDDINGS
# =====================================

def generate_embeddings(chunks):

    embedded_chunks = load_saved_embeddings()

    total_chunks = len(chunks)
    completed = len(embedded_chunks)

    if completed > total_chunks:
        raise ValueError(
            "Saved embeddings exceed the current chunk count."
        )

    if completed == total_chunks:

        print("All embeddings are already generated!")

        return embedded_chunks

    print(f"Total chunks: {total_chunks}")
    print(f"Already completed: {completed}")
    print(f"Remaining: {total_chunks - completed}")

    # Start from the first chunk that has not been saved
    for start in range(completed, total_chunks, BATCH_SIZE):

        batch = chunks[start:start + BATCH_SIZE]

        texts = [chunk["text"] for chunk in batch]

        print(
            f"\nProcessing batch: "
            f"{start + 1} to {start + len(batch)} "
            f"of {total_chunks}"
        )

        try:

            response = client.models.embed_content(
                model=MODEL_NAME,
                contents=texts,
                config=types.EmbedContentConfig(
                    task_type="RETRIEVAL_DOCUMENT",
                    output_dimensionality=768
                )
            )

        except ClientError as error:

            if error.code == 429:

                print("\nGemini API quota reached!")

                print(
                    "Your previously saved embeddings are safe."
                )

                print(
                    "Wait until your quota resets, "
                    "then run this program again."
                )

                return embedded_chunks

            raise

        # Check that every chunk received an embedding
        if (
            not response.embeddings
            or len(response.embeddings) != len(batch)
        ):
            raise RuntimeError(
                "Embedding response count does not match batch size."
            )

        for chunk, embedding in zip(
            batch,
            response.embeddings
        ):

            embedded_chunks.append({

                "text": chunk["text"],

                "metadata": chunk["metadata"],

                "embedding": embedding.values

            })

        # Save after every successful batch
        save_embeddings(embedded_chunks)

        print(
            f"Progress: {len(embedded_chunks)}/{total_chunks}"
        )

        time.sleep(2)

    return embedded_chunks


# =====================================
# 6. MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    print("\nLoading PDF documents...")

    documents = load_pdf_documents()

    print("Total pages:", len(documents))

    print("\nCreating document chunks...")

    chunks = create_document_chunks(documents)

    print("Total chunks:", len(chunks))

    print("\nGenerating remaining embeddings...")

    embedded_chunks = generate_embeddings(chunks)

    print("\n========== EMBEDDING SUMMARY ==========")

    print("Total embedded chunks:", len(embedded_chunks))

    print("Total required chunks:", len(chunks))

    print("Remaining chunks:", len(chunks) - len(embedded_chunks))

    if embedded_chunks:

        print(
            "Embedding dimensions:",
            len(embedded_chunks[0]["embedding"])
        )

        print(
            "First chunk metadata:",
            embedded_chunks[0]["metadata"]
        )

    if len(embedded_chunks) == len(chunks):

        print("\nAll 908 embeddings generated successfully!")

    else:

        print("\nEmbedding generation is incomplete.")

        print("Run the program again when API quota is available.")
