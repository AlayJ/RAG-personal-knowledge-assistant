import gradio as gr

def launch_chat(assistant):
    gr.ChatInterface(
        assistant.chat,
        type="messages",
        title="RAG-Based Personal Knowledge Assistant",
    ).launch()

