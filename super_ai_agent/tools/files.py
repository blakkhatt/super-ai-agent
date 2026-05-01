"""File operations tool."""
import os
from pathlib import Path
from super_ai_agent.tools.registry import ToolRegistry


@ToolRegistry.register(
    name="read_file",
    description="Read the contents of a file. Supports text files of any extension.",
    parameters={
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Absolute or relative path to the file"},
        },
        "required": ["path"],
    },
)
def read_file(path: str) -> str:
    p = Path(path)
    if not p.exists():
        return f"Error: File not found: {path}"
    if not p.is_file():
        return f"Error: Path is not a file: {path}"
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return f"Error reading file: {e}"


@ToolRegistry.register(
    name="write_file",
    description="Write content to a file. Creates parent directories automatically.",
    parameters={
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Absolute or relative path to the file"},
            "content": {"type": "string", "description": "Content to write"},
            "mode": {"type": "string", "description": "Write mode: 'w' for overwrite, 'a' for append", "default": "w"},
        },
        "required": ["path", "content"],
    },
)
def write_file(path: str, content: str, mode: str = "w") -> str:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    try:
        p.write_text(content, encoding="utf-8")
        return f"Successfully wrote {len(content)} bytes to {path}"
    except Exception as e:
        return f"Error writing file: {e}"


@ToolRegistry.register(
    name="list_directory",
    description="List files and directories in a given path.",
    parameters={
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Directory path to list", "default": "."},
        },
        "required": [],
    },
)
def list_directory(path: str = ".") -> str:
    p = Path(path)
    if not p.exists():
        return f"Error: Directory not found: {path}"
    entries = []
    for entry in sorted(p.iterdir()):
        prefix = "[DIR] " if entry.is_dir() else "[FILE] "
        size = ""
        if entry.is_file():
            size = f" ({entry.stat().st_size:,} bytes)"
        entries.append(f"{prefix}{entry.name}{size}")
    if not entries:
        return "Directory is empty."
    return "\n".join(entries)
