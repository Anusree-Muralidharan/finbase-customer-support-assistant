from document_loader import load_pdf_documents


# Chunking configuration
CHUNK_SIZE = 700
CHUNK_OVERLAP = 100


def split_into_chunks(text, chunk_size=CHUNK_SIZE,
                      overlap=CHUNK_OVERLAP):

    chunks = []

    start = 0
    step = chunk_size - overlap

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += step

    return chunks


def create_document_chunks(documents):

    all_chunks = []

    for document in documents:

        text = document["text"]

        metadata = document["metadata"]

        text_chunks = split_into_chunks(text)

        for index, chunk in enumerate(text_chunks):

            all_chunks.append({
                "text": chunk,
                "metadata": {
                    "source": metadata["source"],
                    "page": metadata["page"],
                    "chunk_index": index
                }
            })

    return all_chunks


if __name__ == "__main__":

    # Step 1: Load PDF documents
    documents = load_pdf_documents()

    # Step 2: Create chunks
    chunks = create_document_chunks(documents)

    # Step 3: Display results
    print("\n========== CHUNKING SUMMARY ==========")

    print("Total pages:", len(documents))
    print("Total chunks:", len(chunks))

    print("\n========== FIRST 5 CHUNKS ==========")

    for chunk in chunks[:5]:

        print("\nSource:", chunk["metadata"]["source"])
        print("Page:", chunk["metadata"]["page"])
        print("Chunk:", chunk["metadata"]["chunk_index"])
        print("Characters:", len(chunk["text"]))
        print("Text:", chunk["text"][:200])