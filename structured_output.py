from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

client = OpenAI()

# Unstructured string output
result = client.responses.create(
    model="gpt-4o",
    instructions="You are a helpful assistant.",
    input="Give me the name, age and city of a fictional person."
)

print(result.output_text)

# Naive fix: ask for JSON in prompt
result = client.responses.create(
    model="gpt-4o",
    instructions="You are a helpful assistant. Respond in JSON format.",
    input="Give me the name, age and city of a fictional person."
)

print(result.output_text)

# works sometimes but wraps in ```json``` blocks

# PYDANTIC for structured output

class Person(BaseModel):
    name: str
    age: int
    city: str

result = client.responses.parse(
    model="gpt-4o",
    instructions="You are a helpful assistant.",
    input="Give me the name, age and city of a fictional person.",
    text_format=Person
)

person = result.output_parsed
print(person)
print(person.name)
print(person.age)
print(person.city)