import ollama

def reflect(research_text):

    prompt = f"""
You are a research quality reviewer.

Analyze the research below.

Identify:
1. Missing topics
2. Weak sections
3. What additional information should be collected

Return concise bullet points.

Research:

{research_text}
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