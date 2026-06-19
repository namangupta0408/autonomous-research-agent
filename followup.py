import ollama


def generate_followup_queries(
    topic,
    reflection
):

    prompt = f"""
Topic:
{topic}

Reviewer Feedback:
{reflection}

Generate 3 follow-up research queries.

Return one query per line.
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
