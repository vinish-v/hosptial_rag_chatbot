# Intent classification (Llama 3.2)
from llama_index.llms.ollama import Ollama

llm = Ollama(model="llama3.2:latest", request_timeout=120.0)

def detect_intent(message: str):
    prompt = f"""
You are a strict intent classifier for a hospital chatbot.

Your job is to choose EXACTLY ONE intent based on the user's message.

INTENTS:
1. book_appointment
   - User wants to book, schedule, fix, or take an appointment
   - Mentions words like: book, appointment, consult, see doctor, visit, meet
   - Example: "I want to book an appointment with a cardiologist"

2. general_query
   - User is asking for information
   - Hospital details, services, departments, doctors, timings, location, facilities
   - NO intent to book right now
   - Example: "What departments are available?"
   - Example: "Do you have cardiology services?"

3. unknown
   - Message is unclear, casual, or unrelated
   - Example: "Hi", "Thanks", "Ok"

RULES:
- If the user wants to SCHEDULE or FIX a visit → book_appointment
- If the user only wants INFORMATION → general_query
- If unsure → unknown

User message:
{message}

Return ONLY one word from this list:
book_appointment
general_query
unknown
"""

    
    resp = llm.complete(prompt)
    intent = resp.text.strip().lower()
    
    # Map variations to standard intents
    if "book" in intent or "appointment" in intent:
        return "book_appointment"
    elif "general" in intent or "query" in intent:
        return "general_query"
    else:
        return "general_query"  # Default to general query
