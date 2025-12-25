import json
from core.llm import LLMClient
from core.prompt import build_system_prompt
from tools.registry import TOOLS
from tools import handlers

class PersonalAssistant:
    def __init__(self, name: str, knowledge_base):
        self.name = name
        self.kb = knowledge_base
        self.llm = LLMClient()
        self.system_prompt = build_system_prompt(self.name, self.kb.build_context())

    def _handle_tool_calls(self, tool_calls):
        results = []
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments or "{}")
            fn = getattr(handlers, tool_name, None)
            out = fn(**args) if fn else {}
            results.append(
                {
                    "role": "tool",
                    "content": json.dumps(out),
                    "tool_call_id": tool_call.id,
                }
            )
        return results

    def chat(self, message, history):
        messages = [{"role": "system", "content": self.system_prompt}] + history + [
            {"role": "user", "content": message}
        ]

        while True:
            response = self.llm.create(messages=messages, tools=TOOLS)
            choice = response.choices[0]

            if choice.finish_reason == "tool_calls":
                messages.append(choice.message)
                messages.extend(self._handle_tool_calls(choice.message.tool_calls))
                continue

            return choice.message.content

