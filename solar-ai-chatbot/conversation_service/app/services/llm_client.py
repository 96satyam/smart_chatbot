from openai import OpenAI
from conversation_service.app.core.config import settings
from typing import List, Dict, Any

# This client class encapsulates all interactions with the OpenAI API.
# It is now updated to handle conversation history.

class LLMClient:
    def __init__(self):
        # Initialize the OpenAI client with the API key from our settings.
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set in the environment.")
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)

    def generate_response(
        self,
        system_prompt: str,
        user_prompt: str,
        history: List[Dict[str, Any]] = None
    ) -> str:
        """
        Sends a request to the OpenAI API to get a chat completion,
        now including the conversation history.
        """
        if history is None:
            history = []
            
        # Construct the full message list for the API call.
        # It starts with the system's instructions, followed by the past conversation,
        # and finally the new user message.
        messages = [
            {"role": "system", "content": system_prompt}
        ]
        # Append history messages to the list
        for message in history:
            messages.append({"role": message["role"], "content": message["content"]})
        
        messages.append({"role": "user", "content": user_prompt})

        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=1500 # Adjusted for potentially longer context
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"An error occurred while communicating with OpenAI: {e}")
            return "I'm sorry, but I'm having trouble connecting to my brain right now. Please try again in a moment."
