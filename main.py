import os
import uuid

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
    default_headers={
        "User-Agent": "ai-integ-learning/1.0",
        "x-opencode-session": str(uuid.uuid4()),
    },
)

response = client.chat.completions.create(
    model="deepseek-v4.1-flash",
    messages=[
        {
            "role": "user",
            "content": "Explique o que é uma API REST."
        }
    ],
)

print(response.choices[0].message.content)
