
from config import client
from classifier import init_classifier
from system1 import init_system1
from system2 import init_system2
from router import route_request
from summarizer import summarize_conversation, init_summarizer

# Initialize modules
init_classifier(client)
init_summarizer(client)
init_system1(client)
init_system2(client)

conversation = []
summary = {}

def print_debug(info):
    print("\n--- DEBUG ---")
    for k, v in info.items():
        print(f"{k}: {v}")
    print("-------------\n")

while True:
    user_message = input("\nYou: ").strip()
    if user_message.lower() in {"exit", "quit"}:
        break

    # Update summary every 2 turns (cheap + realistic)
    if len(conversation) % 2 == 0 and conversation:
        summary = summarize_conversation(conversation)

    response = route_request(
        user_message=user_message,
        convo_summary=str(summary)
    )

    # Normalize output
    if isinstance(response, dict):
        assistant_text = response["final_answer"]
        route_used = "system_2"
    else:
        assistant_text = response.choices[0].message.content
        route_used = "system_1"

    print(f"\nAssistant ({route_used}): {assistant_text}")

    print_debug({
        "route": route_used,
        "conversation_summary": summary
    })

    conversation.append({
        "user": user_message,
        "assistant": assistant_text
    })
