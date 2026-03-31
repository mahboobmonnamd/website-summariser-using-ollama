import ollama

def ask_ollama(host: str, model: str, messages: list) -> str:
    client = ollama.Client(host=host)

    response = client.chat(
        model=model,
        messages=messages
    )

    return response.message.content.strip()

