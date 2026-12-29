import os
import time
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    message={
        "role":"user",
        "content":prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model , messages= messages)
    ans = response.choices[0].message.content
    return ans


# bad_prompt="""
# This is a user complaint:
# My laptop is not working 
# Classify this
# """

bad_prompt="""
#ROLE:
You are a support assistant at a mobile/laptop company
#TASK
You have to clarify the issue in a category
#CONSTRAINT
You have to clarify the issue in one of the three categories mainly billing, technical and return
#OUTPUT FORMAT
Your answer should be in one word only. The one word should be one of the categories given in constraints
#EXAMPLE 
For a instance if a user says he wants refund then category is return
#FALLBACK
If the issue is unrelated to any of the categories mentioned in constraints,then the answer should be OTHER 
This is a user complaint:
My gf left me
"""

print(llm_ans(bad_prompt))