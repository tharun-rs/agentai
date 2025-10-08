import os
import json
import openai
from typing import Optional

# If using environment variables
openai.api_key = os.getenv("OPENAI_API_KEY")

async def call_openai(system_message: str, user_message: str) -> str:
    """
    Calls the OpenAI Chat API with system + user messages.
    Returns JSON string expected by orchestrator.
    """
    try:
        response = await openai.ChatCompletion.acreate(
            model="gpt-4o-mini",  # or any preferred model
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message},
            ],
            temperature=0.3,
        )
        raw_text = response["choices"][0]["message"]["content"]

        # Force output to be valid JSON if possible
        # (Instruct your system message to always output JSON)
        return raw_text
    except Exception as e:
        return json.dumps({"action": "reply", "text": f"OpenAI call failed: {e}"})
