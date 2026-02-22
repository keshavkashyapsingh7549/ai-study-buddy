from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from PyPDF2 import PdfReader
from app.services.ai_service import generate_chat_response
from app.services.vector_service import create_vector_store
from app.services.ai_service import answer_from_documents

from app.services.ai_service import (
    generate_explanation,
    generate_summary,
    generate_quiz,
    generate_flashcards,
    generate_chat_response
)

router = APIRouter()


# ----------------------------
# Request Models
# ----------------------------

class TopicRequest(BaseModel):
    topic: str


class TextRequest(BaseModel):
    text: str


class ChatRequest(BaseModel):
    conversation_id: str
    message: str


# ----------------------------
# Endpoints
# ----------------------------

@router.post("/explain")
def explain_topic(request: TopicRequest):
    explanation = generate_explanation(request.topic)
    return {"explanation": explanation}


@router.post("/summarize")
def summarize_text(request: TextRequest):
    summary = generate_summary(request.text)
    return {"summary": summary}


@router.post("/quiz")
def create_quiz(request: TopicRequest):
    quiz = generate_quiz(request.topic)
    return {"quiz": quiz}


@router.post("/flashcards")
def create_flashcards(request: TopicRequest):
    flashcards = generate_flashcards(request.topic)
    return {"flashcards": flashcards}


@router.post("/upload-pdf-summary")
def upload_pdf_summary(file: UploadFile = File(...)):
    reader = PdfReader(file.file)

    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"

    summary = generate_summary(text)

    return {
        "filename": file.filename,
        "summary": summary
    }


@router.post("/chat")
def chat_with_ai(request: ChatRequest):
    reply = generate_chat_response(
        request.conversation_id,
        request.message
    )
    return {"reply": reply}
@router.post("/upload-pdf-rag")
def upload_pdf_rag(file: UploadFile = File(...)):
    reader = PdfReader(file.file)

    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"

    # Split into chunks
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]

    create_vector_store(chunks)

    return {"message": "Document processed and stored in vector database"}
class QuestionRequest(BaseModel):
    question: str


@router.post("/ask-document")
def ask_document(request: QuestionRequest):
    answer = answer_from_documents(request.question)
    return {"answer": answer}
