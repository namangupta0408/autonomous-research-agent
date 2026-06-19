import ollama


def summarize_research(text):

    prompt = f"""
You are a research analyst.

Read the research below and write a concise,
well-structured summary.

Research:

{text}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]