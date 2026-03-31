
from config import load_config
from ollama_llm import ask_ollama
from scraper_website import fetch_website_contents
from summarizer import build_messages


def main():
    config = load_config()

    # url = "https://edwarddonner.com"
    # url = "https://github.com/mahboobmonnamd/system-setup"
    url = "https://www.anthropic.com"
    content = fetch_website_contents(url)
    print("content  ", content)
    messages = build_messages(content)

    result = ask_ollama(
        host=config["ollama_host"],
        model=config["ollama_model"],
        messages=messages
    )

    print(result)


if __name__ == "__main__":
    main()
