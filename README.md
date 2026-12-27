# FinBase – AI-Powered Customer Support Assistant

## Overview

FinBase is an AI-powered financial customer support assistant built using Retrieval-Augmented Generation (RAG). It helps customers find information about banking and financial services by retrieving relevant content from a financial knowledge base before generating an answer.

The system is designed to provide answers grounded in the available documents, with source references showing the document name and page number.

## Live Demo

- **Frontend:** https://finbase-customer-support-assistant-eight.vercel.app
- **Backend API:** https://finbase-customer-support-assistant-7dpa.onrender.com
- **API Documentation:** https://finbase-customer-support-assistant-7dpa.onrender.com/docs
- **GitHub Repository:** https://github.com/Anusree-Muralidharan/finbase-customer-support-assistant

## Features

- PDF document extraction and text preprocessing.
- Text chunking with overlap to preserve context.
- Embedding generation using Google's Gemini Embedding API.
- Vector storage and similarity search using ChromaDB.
- Context-based answer generation using Gemini.
- Source references showing document names and page numbers.
- React-based chat interface.
- FastAPI backend.
- Responses grounded in retrieved knowledge, with fallback messages when information is unavailable.

## Technologies Used

**Backend:** Python, FastAPI

**Frontend:** React.js, Vite, CSS

**AI / RAG:** Gemini API, Gemini Embedding API

**Vector Database:** ChromaDB

**PDF Processing:** PyMuPDF

## RAG Architecture

```text
Financial PDF Documents
          |
          v
   Text Extraction
          |
          v
   Text Preprocessing
          |
          v
    Text Chunking
          |
          v
  Embedding Generation
          |
          v
      ChromaDB
          |
          v
 Customer Question
          |
          v
 Query Embedding
          |
          v
 Similarity Retrieval
          |
          v
 Retrieved Context
          |
          v
    Gemini LLM
          |
          v
 Grounded Answer + Sources
          |
          v
     React UI
```

## Project Structure

```text
finbase-customer-support-assistant/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── services/
│   │       ├── document_loader.py
│   │       ├── chunking.py
│   │       ├── embeddings.py
│   │       ├── vector_store.py
│   │       ├── retriever.py
│   │       ├── answer_generator.py
│   │       └── rag_pipeline.py
│   │
│   └── evaluation/
│       ├── test_questions.json
│       └── evaluate.py
│
├── data/
│   ├── sample_1.pdf
│   ├── sample_2.pdf
│   ├── sample_3.pdf
│   ├── sample_4.pdf
│   ├── sample_5.pdf
│   └── sample_6.pdf
│
├── vector_store/
├── frontend/
├── tests/
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Anusree-Muralidharan/finbase-customer-support-assistant.git
cd finbase-customer-support-assistant
```

### 2. Create and activate a virtual environment

Python 3.12 is recommended.

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Do not commit your API key to GitHub.

### 5. Start the backend

Run from the project root:

```bash
python -m uvicorn app.main:app --app-dir backend --reload
```

Backend URL: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 6. Start the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL: `http://localhost:5173`

## API Endpoint

**POST** `/api/chat`

Example request:

```json
{
  "question": "How can I check my UPI refund status?"
}
```

The API returns a generated answer and source references.

## Evaluation

A set of sample questions is provided in `backend/evaluation/test_questions.json`.

The retrieval evaluation script checks whether relevant document chunks are returned for the test questions and displays their source pages and similarity distances.

Run the evaluation from the project root:

```bash
python backend/evaluation/evaluate.py
```

The current evaluation focuses on retrieval results and source relevance. Precision@K, Recall@K, MRR and automated groundedness evaluation are planned improvements.

## Knowledge Base

The knowledge base contains six financial PDF documents covering:

- Fixed deposits and wealth products
- Payments, UPI and refund settlement
- Credit cards
- Savings accounts and banking operations
- Personal loans
- KYC, compliance and security

## Current Implementation Notes

- Document embeddings use `gemini-embedding-001` with 768 dimensions.
- Answer generation uses `gemini-3.5-flash-lite`.
- ChromaDB stores document vectors and associated metadata.
- The embedding generation process has saved 900 of the 908 document chunks. The remaining 8 chunks can be added by resuming the embedding process when API quota becomes available.
- Gemini API free-tier rate limits may temporarily affect embedding generation and chatbot requests.

## Future Improvements

- Improve retrieval evaluation using Precision@K, Recall@K and MRR.
- Add hybrid search and reranking.
- Improve handling of financial tables and numerical information.
- Add conversation memory and response streaming.
- Expand automated testing and monitoring.

## Project Demonstration Video

[Watch the FinBase Project Demo](https://drive.google.com/file/d/1Z-5jizHAbAAOuQuOeWyzThlQ9zgdLUOt/view?usp=sharing)

## Author

Developed as a Python Full Stack Developer assignment.

