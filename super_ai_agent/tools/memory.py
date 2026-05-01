"""Persistent memory tool."""
import json
import os
from datetime import datetime
from pathlib import Path
from super_ai_agent.tools.registry import ToolRegistry

MEMORY_FILE = os.path.join(os.path.expanduser("~"), ".super_ai_agent_memory.json")


def _load_memory() -> dict:
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {}


def _save_memory(data: dict):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)


@ToolRegistry.register(
    name="save_memory",
    description="Save an important fact, note, or piece of information for future reference. The key must be unique.",
    parameters={
        "type": "object",
        "properties": {
            "key": {"type": "string", "description": "Unique identifier for this memory"},
            "value": {"type": "string", "description": "The information to remember"},
        },
        "required": ["key", "value"],
    },
)
def save_memory(key: str, value: str) -> str:
    data = _load_memory()
    data[key] = {
        "value": value,
        "updated": datetime.now().isoformat(),
    }
    _save_memory(data)
    return f"Saved memory '{key}': {value[:80]}{'...' if len(value) > 80 else ''}"


@ToolRegistry.register(
    name="load_memory",
    description="Retrieve a previously saved memory by its key.",
    parameters={
        "type": "object",
        "properties": {
            "key": {"type": "string", "description": "The key of the memory to retrieve"},
        },
        "required": ["key"],
    },
)
def load_memory(key: str) -> str:
    data = _load_memory()
    if key in data:
        return f"[{data[key]['updated']}] {data[key]['value']}"
    return f"Memory '{key}' not found."


@ToolRegistry.register(
    name="list_memories",
    description="List all saved memory keys and their summaries.",
    parameters={
        "type": "object",
        "properties": {},
        "required": [],
    },
)
def list_memories() -> str:
    data = _load_memory()
    if not data:
        return "No memories saved."
    lines = []
    for key, info in data.items():
        value_preview = info["value"][:60] + "..." if len(info["value"]) > 60 else info["value"]
        lines.append(f"- {key}: {value_preview}")
    return "\n".join(lines)


@ToolRegistry.register(
    name="delete_memory",
    description="Delete a saved memory by its key.",
    parameters={
        "type": "object",
        "properties": {
            "key": {"type": "string", "description": "The key of the memory to delete"},
        },
        "required": ["key"],
    },
)
def delete_memory(key: str) -> str:
    data = _load_memory()
    if key in data:
        del data[key]
        _save_memory(data)
        return f"Deleted memory '{key}'."
    return f"Memory '{key}' not found."
