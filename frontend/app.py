import gradio as gr
import requests

def query_api(query):
    response = requests.post("http://localhost:8000/api/query", json={"query": query})
    return response.json()["response"]

with gr.Blocks() as demo:
    gr.Markdown("## RAG по таможенному законодательству")
    textbox = gr.Textbox(label="Вопрос")
    button = gr.Button("Отправить")
    output = gr.Textbox(label="Ответ")

    button.click(query_api, inputs=textbox, outputs=output)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
