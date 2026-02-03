# router/config.py
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

SYSTEM2_REASONING_MODE = "hidden"  # or "visible"

token = os.getenv("GITHUB_TOKEN")
endpoint = "https://models.github.ai/inference"
MODEL = "gpt-4o"

client = OpenAI(
    base_url=endpoint,
    api_key=token,
)