import ollama

from config import OLLAMA_MODEL


def generate_news_article(topic):

    prompt = f"""
You are a professional journalist.

Write a realistic news article
about the following topic:

{topic}

Requirements:

- Professional tone
- News style
- Headline included
- Around 500 words
- Include recent developments
"""

    response = ollama.chat(

        model=OLLAMA_MODEL,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]