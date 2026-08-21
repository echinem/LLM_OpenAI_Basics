from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()
client = OpenAI()

result = client.responses.create(
    model="gpt-4o",
    input="What os the current weather in Bangalore?"
)
print(result.output_text)

# Define python function
def get_weather(city: str):
    return {
        "city": city,
        "temperature": 20,
        "unit": "celsius",
        "condition": "sunny"
    }

# Describe function to model (tool definition / description)
tools = [
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather for a given city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city to get weather for"
                }
            },
            "required": ["city"]
        }
    }
]

# Send question & tools to model
input_messages = [{"role":"user", "content":"What is the current weather in Bangalore?"}]

result = client.responses.create(
    model="gpt-4o",
    input=input_messages,
    tools=tools
)

print(json.dumps(result.to_dict(), indent=2))

# Extract function name & arguments
tool_call = result.output[0]
function_name = tool_call.name
function_args = json.loads(tool_call.arguments)

# Run the function ourselves
function_result = get_weather({function_args["city"]})
print(f"Tool called: {function_name}({', '.join(f'{k}={v}' for k,v in function_args.items())})")
print(f"Raw result: {function_result}")

# Build full history and send everything back
input_messages.append(tool_call)
input_messages.append({
    "type": "function_call_output",
    "call_id": tool_call.call_id,
    "output": json.dumps(function_result)
})

final_result = client.responses.create(
    model="gpt-4o",
    input = input_messages,
    tools = tools
)

print(f"Final answer: {final_result.output_text}")