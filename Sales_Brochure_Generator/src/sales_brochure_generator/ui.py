from models import stream_brochure
import gradio as gr


def stream_model(company_name, url, model):
    if model=="phi3":
        yield from stream_brochure(company_name, url, "phi3")
    elif model == "llama3.2":
        yield from stream_brochure(company_name, url, "llama3.2")
    elif model == "qwen2.5:0.5b":
            yield from stream_brochure(company_name, url, "qwen2.5:0.5b")
    else:
        raise ValueError("Unknown Model")

message_input = gr.Textbox(label="Enter company:", info="Enter your company name here")
url = gr.Textbox(label="URL", info="Enter url")
message_output=gr.Markdown(label="Response:")
models=gr.Dropdown(["phi3", "llama3.2", "qwen2.5:0.5b"], label="Select model", value="phi3")

ui = gr.Interface(
    fn=stream_model,
    title="Sales Brochure Generator",
    inputs=[message_input,url,  models],
    outputs=[message_output],
    examples=[
        ["Hugging Face", "https://huggingface.co", "phi3"],
        ["Wikipedia", "https://en.wikipedia.org/wiki/List_of_canids", "llama3.2"]
    ],
    flagging_mode="never"
)
ui.launch(inbrowser=True)