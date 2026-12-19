import json
import os

import requests

# Non-streaming API call
response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
        "Content-Type": "application/json",
    },
    data=json.dumps(
        {
            "model": "liquid/lfm-3-1.7b:free",
            "messages": [
                {
                    "role": "user",
                    "content": "How many r's are in the word 'strawberry'?",
                }
            ],
            "reasoning": {"enabled": True},
        }
    ),
)
response.raise_for_status()

data = response.json()
message = data["choices"][0]["message"]
usage = data["usage"]

prompt_tokens = usage.get("prompt_tokens", 0)
completion_tokens = usage.get("completion_tokens", 0)
reasoning_tokens = usage.get("completion_tokens_details", {}).get("reasoning_tokens", 0)
visible_tokens = completion_tokens - reasoning_tokens

print("Response:", message.get("content"))

print("\nToken counts:")
print(f"  - Prompt tokens:     {prompt_tokens}")
print(f"  - Completion tokens: {completion_tokens}")
print(f"  - Reasoning tokens:  {reasoning_tokens}")
print(f"  - Total tokens:      {usage.get('total_tokens', 0)}")

print("\nToken breakdown:")
print(f"  prompt tokens:          {prompt_tokens}")
print(f"  internal reasoning:     {reasoning_tokens}")
print(f"  visible answer tokens:  {visible_tokens}")
print(
    f"  TOTAL tokens:           {prompt_tokens + reasoning_tokens + visible_tokens}"
)
