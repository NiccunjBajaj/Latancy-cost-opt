# router/tools/extractor.py
def extract_fields(text: str, fields: list[str]) -> dict:
    return {field: f"extracted_{field}" for field in fields}
