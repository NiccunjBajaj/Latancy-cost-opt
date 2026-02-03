# router/router.py
from classifier import classify_intent
from system1 import handle_system1
from system2 import handle_system2
from validator import should_escalate

def route_request(user_message, convo_summary):
    decision = classify_intent(user_message, convo_summary)

    if decision["route"] == "system_1":
        response = handle_system1(user_message)
        
        # Check if content exists (it might be None if a tool was called)
        content = response.choices[0].message.content
        
        # Only escalate if we have content to check, or if it's not a tool call
        if content is not None:
            if should_escalate(
                "system_1",
                content,
                decision["confidence"]
            ):
                return handle_system2(user_message, convo_summary)
        
        return response

    return handle_system2(user_message, convo_summary)
