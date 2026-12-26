from .retriever import retrieve_documents
from .answer_generator import generate_answer


def ask_question(question):

    if not question or not question.strip():
        return {
            "answer": "Please enter a question.",
            "sources": []
        }

    # Step 1: Retrieve relevant document chunks
    retrieved_documents = retrieve_documents(question)

    # Step 2: Generate answer using retrieved context
    answer = generate_answer(
        question,
        retrieved_documents
    )

    # Step 3: Extract source references
    sources = []

    seen_sources = set()

    for document in retrieved_documents:
        source_key = (
            document["source"],
            document["page"]
        )

        if source_key not in seen_sources:
            sources.append({
                "source": document["source"],
                "page": document["page"]
            })

            seen_sources.add(source_key)

    # Step 4: Return answer and citations
    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    question = "How can a customer check the status of a UPI refund?"

    result = ask_question(question)

    print("\n========== FINBASE RESPONSE ==========")
    print("\nQuestion:", question)
    print("\nAnswer:", result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print(
            f"- {source['source']} | "
            f"Page {source['page']}"
        )
