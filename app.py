import gradio as gr

from news_writer import generate_news_article


def generate(topic):

    article = generate_news_article(
        topic
    )

    return article


with gr.Blocks() as app:

    gr.Markdown(
        "# AI News Agent"
    )

    topic_input = gr.Textbox(
        label="Enter Topic"
    )

    generate_button = gr.Button(
        "Generate News"
    )

    output_box = gr.Textbox(
        label="Generated Article",
        lines=25
    )

    generate_button.click(
        fn=generate,
        inputs=topic_input,
        outputs=output_box
    )

app.launch()