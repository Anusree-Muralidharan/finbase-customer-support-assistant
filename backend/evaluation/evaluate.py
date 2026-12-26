
import json
import sys
from pathlib import Path

# Add backend folder to Python path
BASE_DIR = Path(__file__).resolve().parents[2]
BACKEND_DIR = BASE_DIR / "backend"

sys.path.insert(0, str(BACKEND_DIR))

from app.services.retriever import retrieve_documents

QUESTIONS_FILE = BASE_DIR / "backend" / "evaluation" / "test_questions.json"


def evaluate_retrieval():

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    successful = 0

    print("\n========== RETRIEVAL EVALUATION ==========")

    for index, item in enumerate(questions, start=1):

        question = item["question"]

        print(f"\nTest {index}/{len(questions)}")
        print("Question:", question)

        try:
            results = retrieve_documents(question, top_k=4)

            if results:
                successful += 1
                print("Retrieved chunks:", len(results))

                for result in results:
                    print(
                        f"Source: {result['source']} | "
                        f"Page: {result['page']} | "
                        f"Distance: {result['distance']:.4f}"
                    )
            else:
                print("No documents retrieved.")

        except Exception as error:
            print("Evaluation error:", error)

    print("\n========== EVALUATION SUMMARY ==========")
    print("Total questions:", len(questions))
    print("Questions with retrieval results:", successful)

    retrieval_rate = successful / len(questions) * 100

    print(f"Retrieval success rate: {retrieval_rate:.2f}%")


if __name__ == "__main__":
    evaluate_retrieval()
