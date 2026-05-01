# Super AI Agent

Uncensored, multi-tool AI agent powered by Ollama with a beautiful Gradio GUI. More capable than typical AI assistants.

## Features

- **Web Search** - DuckDuckGo integration for current information
- **Code Execution** - Run Python code for calculations, data analysis, file generation
- **File Operations** - Read, write, and list files and directories
- **Web Scraping** - Extract content from any URL
- **Persistent Memory** - Save and recall information across sessions
- **Multi-Tool Reasoning** - Agent chains multiple tool calls to solve complex tasks
- **Uncensored** - No restrictions on what the agent will attempt
- **GUI + CLI** - Beautiful Gradio interface or command-line mode

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Launch the GUI
python main.py

# CLI mode
python main.py --mode cli

# Custom model
python main.py --model dolphin3:8b --temperature 0.8
```

## Available Models

- `dolphin-mixtral:8x7b` (default, most capable)
- `dolphin3:8b` (faster, good balance)
- `llama3.1:8b`
- `mistral:7b`
- `qwen2.5:7b`
- `deepseek-r1:8b`

## Tools

| Tool | Description |
|------|-------------|
| `web_search` | Search the web via DuckDuckGo |
| `execute_code` | Run Python code |
| `read_file` | Read file contents |
| `write_file` | Write content to files |
| `list_directory` | List directory contents |
| `web_scrape` | Extract text from URLs |
| `save_memory` | Store information persistently |
| `load_memory` | Retrieve stored information |
| `list_memories` | List all saved memories |
| `delete_memory` | Remove a stored memory |

## CLI Commands

- `/help` - Show commands
- `/tools` - List available tools
- `/model <name>` - Switch model
- `/reset` - Clear chat history
- `/quit` - Exit

## Configuration

See `super_ai_agent/config.py` for all configuration options. The agent uses Ollama as its backend.

## License

MIT
