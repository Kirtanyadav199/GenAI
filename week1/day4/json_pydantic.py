import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
  raise ValueError("API error: missing GROQ_API_KEY")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"

from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema = Ticket.model_json_schema()

response_format ={
   "type" :"json_object"
}

system_prompt = f"""
Extract personal information from the ticket strictly based on this schema and give a json output.
{schema}
"""
message_system = {
   "role": "system",
   "content":system_prompt
}

text = "Hello my name is Kirtan, i have an iphone which is not working at all. My address is indore. My email is kirtan99@gmail.com. My phone number is 6265445566"
prompt = f"""
This is a customer ticket. Please extract personal information from this.
{text}
"""

message = {
"role": role,
"content": prompt,
}
messages = [message_system,message]

response = client.chat.completions.create(
model=model,
messages=messages,
response_format=response_format
)

# print(response)
# print(response.choices[0].message.content)

answer = response.choices[0].message.content
print(answer)


# isko padhte kaise hain
import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)

# inko aage pass kar sakte hain
print(ticket.name)
print(ticket.email)
print(ticket.issue)


## Homework : Build an HR resume parser using structured LLM outputs.
## 1. Read a resume (PDF or Word) using file handling.
## 2. Extract structured fields such as experience, skills, and projects
## 3. Match extracted details against HR job requirements (e.g., years of experience, skills, projects) 
## 4. Output a candidate fit percentage so HR can decide whether to reach out 