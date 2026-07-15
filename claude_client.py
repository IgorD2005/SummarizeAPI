import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def summarize_text(text: str) -> str:
    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=300,
        messages=[
            {"role": "user", "content": f"Summarize this text in 2-3 sentences:\n\n{text}"}
        ]
    )
    return response.content[0].text

def classify_text(text: str) -> str:
    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=100,
        messages=[
            {"role": "user", "content": f"Classify the sentiment of this text as positive, negative, or neutral. Respond with just one word.\n\nText: {text}"}
        ]
    )
    return response.content[0].text