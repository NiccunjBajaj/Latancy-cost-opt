# router/system1.py
from config import MODEL
from tools.formatter import format_text
from tools.extractor import extract_fields

def init_system1(openai):
    global client
    client = openai

SYSTEM1_PROMPT = """
You are a fast assistant optimized for low-latency responses.

Rules:
- Do not perform multi-step reasoning.
- Use tools when the task is clear and mechanical.
- If the task seems ambiguous or requires planning, respond normally.

Never explain your reasoning.
"""

def handle_system1(user_message: str):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM1_PROMPT},
            {"role": "user", "content": user_message}
        ],
        temperature=0.3,
        tools=[
            {
                "type": "function",
                "function": {
                    "name": "format_text",
                    "description": "Format text in a specific style",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "text": {"type": "string"},
                            "style": {"type": "string"}
                        },
                        "required": ["text", "style"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "extract_fields",
                    "description": "Extract structured fields from text",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "text": {"type": "string"},
                            "fields": {
                                "type": "array",
                                "items": {"type": "string"}
                            }
                        },
                        "required": ["text", "fields"]
                    }
                }
            }
        ]
    )

    return response
