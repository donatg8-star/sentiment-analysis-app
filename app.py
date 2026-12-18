import gradio as gr
from transformers import pipeline

MAX_CHARS = 500

clf = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english",
)

def predict(text):
    text = (text or "").strip()
    if not text:
        return "Please enter some text."
    if len(text) > MAX_CHARS:
        return f"Input too long ({len(text)} chars). Limit is {MAX_CHARS}."
    result = clf(text)[0]
    return f"{result['label']} ({result['score']:.0%} confidence)"

demo = gr.Interface(
    fn=predict,
    inputs=gr.Textbox(lines=4, max_length=MAX_CHARS, label="Your text"),
    outputs=gr.Textbox(label="Sentiment"),
    flagging_mode="never",
    title="Sentiment Classifier",
    description="Max 500 characters. Inputs are not stored. Please don't enter personal data.",
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
