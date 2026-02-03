# router/validator.py
def should_escalate(
    route: str,
    response_text: str,
    confidence: float
) -> bool:
    if route == "system_1":
        if confidence < 0.6:
            return True
        if len(response_text.strip()) < 20:
            return True
    return False
