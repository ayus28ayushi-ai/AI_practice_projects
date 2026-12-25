from prompts import system_message
from model import ollama
from tools import tools, handle_tool_call
import gradio as gr

def chat(message, history):
    history = [{"role" : h["role"], "content": h["content"]} for h in history]
    messages = [{"role" : "system", "content": system_message}] + history + [{"role":"user", "content" : message}]
    response= ollama.chat.completions.create(
        model="llama3.2",
        reasoning_effort="none",
        messages=messages,
        tools=tools
    )

    if response.choices[0].finish_reason == "tool_calls":
        assistant_message = response.choices[0].message
        response = handle_tool_call(assistant_message)
        messages.append(assistant_message)
        messages.extend(response)

        response = ollama.chat.completions.create(
            model="llama3.2",
            reasoning_effort="none",
            messages=messages
        )

    return response.choices[0].message.content

gr.ChatInterface(fn=chat).launch(inbrowser=True)