"""Main entry point for the Super AI Agent."""
import argparse
from super_ai_agent.config import AgentConfig
from super_ai_agent.core import Agent
from super_ai_agent.gui.app import create_interface
from super_ai_agent.tools.registry import ToolRegistry


def cli_mode():
    """Run in CLI mode."""
    config = AgentConfig(
        model=args.model,
        temperature=args.temperature,
        max_tool_calls_per_turn=args.max_tool_calls,
        uncensored=args.uncensored,
    )
    agent = Agent(config=config)

    print("\n" + "=" * 60)
    print("  SUPER AI AGENT - CLI Mode")
    print("  Model:", config.model)
    print("  Tools:", ", ".join(ToolRegistry.list_tools().keys()))
    print("=" * 60)
    print("Type /help for commands, /reset to clear, /quit to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("/quit", "/exit", "/q"):
            print("Goodbye!")
            break

        if user_input.lower() == "/reset":
            agent.reset()
            print("Chat history cleared.")
            continue

        if user_input.lower() == "/help":
            print("\nCommands:")
            print("  /reset  - Clear chat history")
            print("  /tools  - List available tools")
            print("  /quit   - Exit")
            continue

        if user_input.lower() == "/tools":
            print("\nAvailable tools:")
            for name, info in ToolRegistry.list_tools().items():
                print(f"  {name}: {info['description']}")
            continue

        if user_input.lower().startswith("/model "):
            agent.config.model = user_input.split(" ", 1)[1]
            print(f"Model set to: {agent.config.model}")
            continue

        try:
            print("\nAgent: ", end="", flush=True)
            response = agent.chat(user_input)
            print(response + "\n")
        except Exception as e:
            print(f"\nError: {e}\n")


def gui_mode():
    """Run in GUI mode."""
    config = AgentConfig(
        model=args.model,
        temperature=args.temperature,
        max_tool_calls_per_turn=args.max_tool_calls,
        uncensored=args.uncensored,
    )
    app = create_interface(config)
    app.launch(
        server_name=args.host,
        server_port=args.port,
        share=args.share,
        inbrowser=args.open_browser,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Super AI Agent - Uncensored Multi-Tool AI")
    parser.add_argument("--model", type=str, default="dolphin-mixtral:8x7b", help="Ollama model name")
    parser.add_argument("--temperature", type=float, default=0.7, help="Temperature (0.0-1.5)")
    parser.add_argument("--max-tool-calls", type=int, default=10, help="Max tool calls per turn")
    parser.add_argument("--mode", type=str, default="gui", choices=["cli", "gui"], help="Run mode")
    parser.add_argument("--host", type=str, default="127.0.0.1", help="Server host")
    parser.add_argument("--port", type=int, default=7860, help="Server port")
    parser.add_argument("--share", action="store_true", help="Create public share link")
    parser.add_argument("--open-browser", action="store_true", help="Open browser automatically")
    parser.add_argument("--no-uncensored", action="store_true", help="Disable uncensored mode")
    args = parser.parse_args()

    if args.no_uncensored:
        args.uncensored = False
    else:
        args.uncensored = True

    if args.mode == "cli":
        cli_mode()
    else:
        gui_mode()
