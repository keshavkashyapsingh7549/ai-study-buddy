from groq import Groq
from dotenv import load_dotenv
import os
from app.services.vector_service import search_similar

load_dotenv()

client = Groq(api_key=os.getenv("ENTER YOUR API KEY"))

MODEL_NAME = "llama-3.3-70b-versatile"
# Simple in-memory storage
conversation_memory = {}


def generate_explanation(topic: str):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "Explain the topic in simple and clear language for students."},
            {"role": "user", "content": topic}
        ]
    )
    return response.choices[0].message.content


def generate_summary(text: str):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "Summarize the following content in short bullet points."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content


def generate_quiz(topic: str):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "Generate 5 multiple choice questions with 4 options each and mark the correct answer."},
            {"role": "user", "content": topic}
        ]
    )
    return response.choices[0].message.content


def generate_flashcards(topic: str):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "Create 5 flashcards in Question - Answer format for study revision."},
            {"role": "user", "content": topic}
        ]
    )
    return response.choices[0].message.content
def generate_chat_response(conversation_id: str, message: str):
    
    if conversation_id not in conversation_memory:
        conversation_memory[conversation_id] = [
            {"role": "system", "content": "You are an intelligent AI Study Buddy helping students learn step by step."}
        ]
    
    # Add user message
    conversation_memory[conversation_id].append(
        {"role": "user", "content": message}
    )

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=conversation_memory[conversation_id]
    )

    ai_reply = response.choices[0].message.content

    # Add AI response to memory
    conversation_memory[conversation_id].append(
        {"role": "assistant", "content": ai_reply}
    )

    return ai_reply
def answer_from_documents(question: str):
    relevant_chunks = search_similar(question)

    context = "\n".join(relevant_chunks)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "Answer the question based only on the provided context."
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{question}"
            }
        ]
    )

    return response.choices[0].message.content