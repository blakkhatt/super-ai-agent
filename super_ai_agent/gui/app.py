"""Gradio GUI interface for the Super AI Agent."""
import json
import gradio as gr
from super_ai_agent.config import AgentConfig
from super_ai_agent.core import Agent
from super_ai_agent.tools.registry import ToolRegistry


def create_interface(config: AgentConfig | None = None):
    cfg = config or AgentConfig()
    agent = Agent(config=cfg)
    tool_log = []

    def _on_tool_call(name, args):
        tool_log.append(f"[TOOL] {name}({json.dumps(args, indent=2)})")

    def chat_response(message, history, max_tool_calls, temperature, model, thinking_steps):
        agent.config.max_tool_calls_per_turn = max_tool_calls
        agent.config.temperature = temperature
        agent.config.model = model
        agent.config.max_thinking_steps = thinking_steps
        agent.config.context_window = thinking_steps * 1024

        tool_log.clear()

        messages = []
        for user_msg, bot_msg in history:
            messages.append({"role": "user", "content": user_msg})
            if bot_msg:
                messages.append({"role": "assistant", "content": bot_msg})

        agent.messages = [{"role": "user", "content": user_msg} for user_msg, _ in history]
        agent.messages.append({"role": "user", "content": message})

        response = agent._chat_sync()

        tool_summary = "\n".join(tool_log) if tool_log else "No tools used."

        return response, tool_summary

    def reset_chat():
        agent.reset()
        return "", "", ""

    css = """
    .main-title {text-align: center; color: #00ff88; font-size: 2em; font-weight: bold; text-shadow: 0 0 10px #00ff88;}
    .tool-box {background: #1a1a2e; border: 1px solid #333; border-radius: 8px;}
    .stats-box {background: #16213e; border: 1px solid #0f3460; border-radius: 8px;}
    #chatbot {background: #0a0a0f !important; border-radius: 12px !important;}
    """

    with gr.Blocks(css=css, theme=gr.themes.Monochrome(primary_hue="green", secondary_hue="green")) as app:
        gr.HTML('<div class="main-title">SUPER AI AGENT</div>')
        gr.HTML('<p style="text-align:center;color:#888;">Uncensored Multi-Tool AI Agent | Powered by Ollama</p>')

        with gr.Row():
            with gr.Column(scale=3):
                chatbot = gr.Chatbot(
                    label="Conversation",
                    height=500,
                    bubble_full_width=False,
                    avatar_images=("🧑", "🤖"),
                )
                msg = gr.Textbox(
                    placeholder="Ask me anything... I have web search, code execution, file operations, memory, and web scraping tools.",
                    label="Message",
                    lines=2,
                )

            with gr.Column(scale=1):
                gr.HTML('<div class="stats-box" style="padding:12px;"><h3 style="color:#00ff88;margin:0 0 8px;">Tools</h3>')
                tool_output = gr.Textbox(label="Tool Execution Log", lines=15, interactive=False)
                gr.HTML('</div>')

        with gr.Row():
            submit = gr.Button("Send", variant="primary", size="lg")
            clear = gr.Button("Clear", variant="secondary", size="lg")

        with gr.Accordion("Settings", open=False):
            with gr.Row():
                model = gr.Dropdown(
                    choices=["dolphin-mixtral:8x7b", "dolphin3:8b", "llama3.1:8b", "mistral:7b", "qwen2.5:7b", "deepseek-r1:8b"],
                    value=cfg.model,
                    label="Model",
                )
                temperature = gr.Slider(0.0, 1.5, value=cfg.temperature, step=0.1, label="Temperature")
                max_tool_calls = gr.Slider(1, 30, value=10, step=1, label="Max Tool Calls Per Turn")
                thinking_steps = gr.Slider(4, 64, value=32, step=4, label="Context Window (K tokens)")

        def handle_message(message, history, max_tool_calls, temperature, model, thinking_steps):
            if not message or not message.strip():
                yield history, "", history
            history.append((message, ""))
            yield history, "", history

            response, tool_summary = chat_response(message, history[:-1], max_tool_calls, temperature, model, thinking_steps)

            history[-1] = (message, response)
            yield history, tool_summary, history

        submit.click(
            fn=handle_message,
            inputs=[msg, chatbot, max_tool_calls, temperature, model, thinking_steps],
            outputs=[chatbot, tool_output, chatbot],
        )

        msg.submit(
            fn=handle_message,
            inputs=[msg, chatbot, max_tool_calls, temperature, model, thinking_steps],
            outputs=[chatbot, tool_output, chatbot],
        )

        clear.click(fn=reset_chat, outputs=[msg, tool_output, chatbot])

    return app
