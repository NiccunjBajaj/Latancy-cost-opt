# router/summarizer.py
from config import MODEL
from pydantic import BaseModel

class ConvoSummary(BaseModel):
    current_task: str
    requires_reasoning: bool
    unresolved: bool
    complexity_score: float

def init_summarizer(openai):
    global client
    client = openai

def summarize_conversation(messages: list) -> dict:
    prompt = """
You summarize conversations for routing decisions.
"""

    response = client.beta.chat.completions.parse(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": str(messages)}
        ],
        temperature=0,
        response_format=ConvoSummary
    )

    return response.choices[0].message.parsed.model_dump()
