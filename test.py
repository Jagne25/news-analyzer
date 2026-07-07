import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()                                   # načíta .env
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

odpoved = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=100,
    messages=[{"role": "user", "content": "Povedz ahoj v jednej vete."}]
)

print(odpoved.content[0].text)
