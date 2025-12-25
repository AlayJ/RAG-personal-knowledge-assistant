from openai import OpenAI
from config.settings import MODEL_NAME

class LLMClient:
    def __init__(self):
        self.client = OpenAI()

    def create(self, messages, tools):
        return self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            tools=tools,
        )

