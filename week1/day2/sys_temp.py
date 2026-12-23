import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

message_system = {
"role": "system",
"content": "You are my GF."
}

message = {
"role": "user",
"content": "I Love You"
}

response = client.chat.completions.create(
model="openai/gpt-oss-120b",
messages=[message_system, message],
temperature=0
)

print(response)
print(response.choices[0].message.content)