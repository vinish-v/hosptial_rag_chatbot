# Entity extraction (Llama 3.2)
from llama_index.llms.ollama import Ollama

llm = Ollama(model="llama3.2:latest", request_timeout=120.0)

def extract_entities(message: str):
    prompt = f"""Extract appointment booking details from this message.

Extract these fields:
- doctor_name: Name of the doctor (null if not mentioned)
- specialization: Medical specialty like cardiology, neurology, etc. (null if not mentioned)
- preferred_date: Date for appointment (null if not mentioned)
- preferred_time: Time for appointment (null if not mentioned)

User message: "{message}"

Respond in this exact JSON format:
{{
    "doctor_name": null,
    "specialization": null,
    "preferred_date": null,
    "preferred_time": null
}}

JSON:"""
    
    resp = llm.complete(prompt)
    try:
        import json
        # Extract JSON from response
        text = resp.text.strip()
        if '```' in text:
            text = text.split('```')[1]
            if text.startswith('json'):
                text = text[4:]
        return json.loads(text)
    except:
        return {
            "doctor_name": None,
            "specialization": None,
            "preferred_date": None,
            "preferred_time": None
        }
