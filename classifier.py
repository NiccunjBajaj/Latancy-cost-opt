# router/classifier.py
from config import MODEL
from pydantic import BaseModel

class IntentDecision(BaseModel):
    route: str
    confidence: float
    reason: str

def init_classifier(openai):
    global client
    client = openai

def classify_intent(user_message: str, convo_summary: str) -> dict:
    prompt = f"""
You are an intent router for an AI system.

User message:
{user_message}

Conversation context:
{convo_summary}

Decide whether this requires system_1 or system_2.
system_1 is for simple, direct, mechanical tasks.
system_2 is for complex, ambiguous, multi-step reasoning.
"""

    response = client.beta.chat.completions.parse(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        response_format=IntentDecision
    )

    return response.choices[0].message.parsed.model_dump()
