"""Tool registry."""
from typing import Any, Callable


class ToolRegistry:
    _tools: dict[str, dict[str, Any]] = {}

    @classmethod
    def register(cls, name: str, description: str, parameters: dict[str, Any]):
        def decorator(func: Callable) -> Callable:
            cls._tools[name] = {
                "function": func,
                "description": description,
                "parameters": parameters,
            }
            return func
        return decorator

    @classmethod
    def get(cls, name: str) -> dict[str, Any]:
        return cls._tools.get(name)

    @classmethod
    def call(cls, name: str, **kwargs) -> Any:
        tool = cls._tools.get(name)
        if not tool:
            return f"Error: Tool '{name}' not found"
        try:
            return tool["function"](**kwargs)
        except Exception as e:
            return f"Error executing '{name}': {str(e)}"

    @classmethod
    def list_tools(cls) -> dict[str, dict]:
        return {
            name: {
                "description": info["description"],
                "parameters": info["parameters"],
            }
            for name, info in cls._tools.items()
        }

    @classmethod
    def to_ollama_tools(cls) -> list[dict]:
        tools = []
        for name, info in cls._tools.items():
            tools.append({
                "type": "function",
                "function": {
                    "name": name,
                    "description": info["description"],
                    "parameters": info["parameters"],
                }
            })
        return tools
