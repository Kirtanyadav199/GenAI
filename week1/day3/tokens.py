import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

prompt1 = "Hi"
prompt2 = "Explain time travel in detail under 100 words"
prompt3 = "Write a 1000 words essay on Machine Learning"

prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:
 response = client.chat.completions.create(
 model="openai/gpt-oss-120b",
 messages=[
 {"role": "user", "content": prompt}
 ],
 max_tokens=50
 )

 usage = response.usage
 prompt_tokens = usage.prompt_tokens
 completion_tokens = usage.completion_tokens
 total_tokens = prompt_tokens + completion_tokens

 print("Prompt:", prompt)
 print("Prompt tokens:", prompt_tokens)
 print("Completion tokens:", completion_tokens)
 print("Total tokens:", total_tokens)
 print("Finish reason:", response.choices[0].finish_reason)
 print(response.choices[0].message.content)
 print("-" * 40)