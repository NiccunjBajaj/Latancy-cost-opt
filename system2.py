# router/system2.py
from config import SYSTEM2_REASONING_MODE, MODEL

def init_system2(openai):
    global client
    client = openai

def handle_system2(user_message: str, convo_summary: str) -> dict:
    system_prompt = """
You are a careful assistant designed to solve complex or ambiguous tasks.

Think step by step internally to ensure correctness.
Do NOT reveal your internal reasoning unless explicitly instructed.

Focus on:
- correctness
- tradeoffs
- clear conclusions
"""

    if SYSTEM2_REASONING_MODE == "visible":
        system_prompt += "\nYou may show your reasoning explicitly."

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"""
User message:
{user_message}

Conversation context:
{convo_summary}
"""}
        ],
        temperature=0.2
    )

    return {
        "final_answer": response.choices[0].message.content,
        "confidence": 0.9,  # placeholder; we’ll improve this
        "needs_escalation": False
    }
