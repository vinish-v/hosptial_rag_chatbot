# FastAPI entry point
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from llm.intent import detect_intent
from llm.entities import extract_entities
from rag.query import ask_rag
from booking.service import book_appointment

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    user_message = req.message

    intent = detect_intent(user_message)

    # 1️⃣ RAG
    if intent == "unknown":
        return {
        "reply": "Hello 👋 I can help you with hospital information or booking an appointment. What would you like to know?"
        }


    # 2️⃣ BOOKING
    if intent == "book_appointment":
        entities = extract_entities(user_message)

        missing = [k for k, v in entities.items() if v is None]
        if missing:
            return {
                "reply": f"Please provide {missing[0].replace('_',' ')}."
            }

        result = book_appointment(
            patient_name="Guest",
            phone="0000000000",
            slot_id=1  # TEMP (Phase 5: slot selection)
        )
        return {"reply": result["message"]}

    return {
        "reply": "I can help with hospital information or booking appointments."
    }
