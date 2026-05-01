"""Core agent engine with Ollama integration and tool calling."""
import json
from typing import Callable
import ollama
from super_ai_agent.config import AgentConfig
from super_ai_agent.tools.registry import ToolRegistry


class Agent:
    def __init__(self, config: AgentConfig | None = None, on_tool_call: Callable | None = None):
        self.config = config or AgentConfig()
        self.client = ollama.Client(host=self.config.ollama_base_url)
        self.messages = []
        self.on_tool_call = on_tool_call
        self._total_tool_calls = 0

    def reset(self):
        self.messages = []
        self._total_tool_calls = 0

    def chat(self, user_message: str, stream: bool = False) -> str:
        self.messages.append({"role": "user", "content": user_message})

        if not stream:
            return self._chat_sync()
        return self._chat_stream()

    def _chat_sync(self) -> str:
        response = self.client.chat(
            model=self.config.model,
            messages=[{"role": "system", "content": self.config.get_system_prompt()}] + self.messages,
            tools=ToolRegistry.to_ollama_tools(),
            options={
                "temperature": self.config.temperature,
                "num_ctx": self.config.context_window,
            },
        )

        msg = response["message"]
        self.messages.append(msg)

        if msg.get("tool_calls"):
            for tool_call in msg["tool_calls"]:
                fn_name = tool_call["function"]["name"]
                fn_args = tool_call["function"]["arguments"]

                if self.on_tool_call:
                    self.on_tool_call(fn_name, fn_args)

                result = ToolRegistry.call(fn_name, **fn_args)
                self._total_tool_calls += 1
                self.messages.append({
                    "role": "tool",
                    "content": str(result),
                })

            if self._total_tool_calls < self.config.max_tool_calls_per_turn:
                return self._chat_sync()

        content = msg.get("content", "")
        return content

    def _chat_stream(self):
        stream = self.client.chat(
            model=self.config.model,
            messages=[{"role": "system", "content": self.config.get_system_prompt()}] + self.messages,
            tools=ToolRegistry.to_ollama_tools(),
            stream=True,
            options={
                "temperature": self.config.temperature,
                "num_ctx": self.config.context_window,
            },
        )

        full_content = ""
        for chunk in stream:
            if chunk["message"].get("content"):
                full_content += chunk["message"]["content"]
                yield chunk["message"]["content"]

        if full_content.strip():
            self.messages.append({"role": "assistant", "content": full_content})
