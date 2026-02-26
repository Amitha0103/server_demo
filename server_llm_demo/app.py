import os
import gradio as gr
from llm_client import ask_llm

chat_history = []

def chatbot(user_input):
    response = ask_llm(user_input)
    chat_history.append((user_input, response))

    history_text = ""
    for q, a in chat_history:
        history_text += f"User: {q}\nBot: {a}\n\n"

    return history_text

demo = gr.Interface(
    fn=chatbot,
    inputs="text",
    outputs="text",
    title="AI Chatbot Demo"
)

port = int(os.environ.get("PORT", 7860))

demo.launch(server_name="0.0.0.0", server_port=port)