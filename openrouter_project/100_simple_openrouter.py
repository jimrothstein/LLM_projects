# 100_
# use openrouter/model and its api for simple LLM response.
import json
import os

import requests

# First API call with reasoning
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

# Extract the assistant message with reasoning_details
response = response.json()
response = response["choices"][0]["message"]
print("First response:", response.get("content"))

# Preserve the assistant message with reasoning_details
messages = [
    {"role": "user", "content": "How many r's are in the word 'strawberry'?"},
    {
        "role": "assistant",
        "content": response.get("content"),
        "reasoning_details": response.get("reasoning_details"),  # Pass back unmodified
    },
    {"role": "user", "content": "Are you sure? Think carefully."},
]

# Second API call - model continues reasoning from where it left off
response2 = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
        "Content-Type": "application/json",
    },
    data=json.dumps(
        {
            "model": "liquid/lfm-3-1.7b:free",
            "messages": messages,  # Includes preserved reasoning_details
            "reasoning": {"enabled": True},
        }
    ),
)
response2.raise_for_status()
print("Second response:", response2.json()["choices"][0]["message"].get("content"))
