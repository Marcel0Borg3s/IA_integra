import os
import uuid
from openai import OpenAI
from dotenv import load_dotenv
from prompt import system_prompt, system_query


load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
    default_headers={
        "x-opencode-session": str(uuid.uuid4()),
    },
)

stream = client.chat.completions.create(
    model='deepseek-v4.1-flash',
    # model="glm-5.3-flash",
    messages=[
        {'role': 'system', 
         'content': system_prompt,
         },
        {'role': 'user', 
         'content': system_query
        }
    ],
    stream=True,
    # max_tokens=200,
    temperature=2 # Limite de 0 a 2, sendo 0 objetiva e 2 criativa
)

for chunk in stream:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end='')
