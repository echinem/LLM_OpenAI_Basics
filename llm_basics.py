from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI()

# Simplest API call structure
result = client.response.create(
    model = "gpt-4o",
    input="What is the square root of 49?"
)

print(result)
print(result.output_text)

# Raw response (dictionary) 
print(json.dumps(result.to_dict(), indent=2))

# Multi-turn conversation
result = client.responses.create(
    model="gpt-4o",
    instructions="You are a helpful assistant.",
    input=[
        {"role":"system","content":"You are a helpful assistant."},
        {"role":"user", "content":"My name is Himangi."},
        {"role": "assistant", "content":"Nice to meet you Himangi!"},
        {"role":"user", "content": "What is my name?"}
    ]
)

print(result.output_text)

# Arguments such as system prompt, temperature, max_tokens
result = client.responses.create(
    model="gpt-4o",
    instructions="You are a helpful assistant who makes jokes.",
    input="What is the square root of 7?",
    temperature=0.7,
    max_tokens=100
)

print(result.output_text)

# Streaming
stream = client.responses.create(
    model="gpt-4o",
    instructions="You are a helpful assistant who makes jokes.",
    input="Tell me a short story about a cat.",
    stream=True
)

for event in stream:
    if hasattr(event, 'delta'):
        print(event.delta, end="", flush=True)