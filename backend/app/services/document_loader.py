import fitz
import re
from pathlib import Path


# Locate the project's data folder
BASE_DIR = Path(__file__).resolve().parents[3]
DATA_DIR = BASE_DIR / "data"


def clean_text(text):
    """Clean unnecessary whitespace while preserving line breaks."""

    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def load_pdf_documents():
    """Extract text from all PDF files in the data folder."""

    documents = []

    pdf_files = sorted(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in {DATA_DIR}"
        )

    for pdf_path in pdf_files:

        print(f"\nProcessing: {pdf_path.name}")

        pdf = fitz.open(pdf_path)

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text")
            text = clean_text(text)

            if text:
                documents.append({
                    "text": text,
                    "metadata": {
                        "source": pdf_path.name,
                        "page": page_number
                    }
                })

        pdf.close()

    return documents


if __name__ == "__main__":

    documents = load_pdf_documents()

    print("\n========== EXTRACTION SUMMARY ==========")
    print(f"Total pages extracted: {len(documents)}")

    for document in documents:
        print(
            f"{document['metadata']['source']} | "
            f"Page {document['metadata']['page']} | "
            f"{len(document['text'])} characters"
        )

    print("\n========== SAMPLE EXTRACTED TEXT ==========")

    if documents:
        print(documents[0]["text"][:500])