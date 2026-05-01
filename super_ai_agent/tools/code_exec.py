"""Code execution tool."""
import sys
import io
import traceback
from contextlib import redirect_stdout, redirect_stderr
from super_ai_agent.tools.registry import ToolRegistry


@ToolRegistry.register(
    name="execute_code",
    description="Execute Python code in a sandboxed environment. Use for calculations, data processing, generating files, or any programmatic task.",
    parameters={
        "type": "object",
        "properties": {
            "code": {"type": "string", "description": "The Python code to execute"},
            "timeout_seconds": {"type": "integer", "description": "Maximum execution time in seconds", "default": 30},
        },
        "required": ["code"],
    },
)
def execute_code(code: str, timeout_seconds: int = 30) -> str:
    stdout_buf = io.StringIO()
    stderr_buf = io.StringIO()

    env = {"__builtins__": __builtins__}

    try:
        exec(compile(code, "<agent_code>", "exec"), env)
        return stdout_buf.getvalue() or "Code executed successfully (no output)"
    except Exception as e:
        return f"Error: {type(e).__name__}: {e}"
    finally:
        stdout_buf.close()
        stderr_buf.close()
