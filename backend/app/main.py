
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.services.rag_pipeline import ask_question

app = FastAPI(
    title="FinBase Customer Support Assistant",
    description="AI-powered financial support using RAG",
    version="1.0.0"
)

# Allow the React frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
   allow_origins=[
    "http://localhost:5173",
    "https://finbase-customer-support-assistant-eight.vercel.app"
],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[dict]


@app.get("/")
def home():
    return {
        "message": "FinBase Customer Support API is running!"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        result = ask_question(request.question)
        return result

    except Exception as error:
        print("Chat API error:", error)
        raise HTTPException(
            status_code=500,
            detail="Unable to process your question. Please try again."
        )
