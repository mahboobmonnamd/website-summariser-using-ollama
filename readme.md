# Website Summarizer (Ollama + Python)

A simple Python project that:

* Scrapes website content
* Cleans HTML noise
* Sends it to a local LLM (Ollama)
* Returns a short, snarky markdown summary

---

## 🚀 Features

* Uses local LLM via Ollama (no API cost)
* Clean separation of scraper, LLM, and main logic
* Environment-based configuration
* Easily extensible (swap model, prompts, or input source)

---

## 📁 Project Structure

```
project/
├── app/
│   ├── main.py        # Entry point
│   ├── llm.py         # Ollama interaction
│   ├── scraper.py     # Website content extraction
│   └── config.py      # Env loading
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Install dependencies

```
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

If you don’t have one yet:

```
pip install python-dotenv httpx beautifulsoup4 ollama
```

---

### 2. Install and run Ollama

Install Ollama and pull a model:

```
ollama pull llama3.2:3b
ollama serve
```

---

### 3. Verify Ollama is reachable

From another machine (or same network):

```
curl http://192.168.88.35:11434/api/tags
```

If this works, your setup is correct.

---

### 4. Configure environment

Create a `.env` file:

```
OLLAMA_HOST=http://192.168.88.35:11434
OLLAMA_MODEL=llama3.2:3b
```

---

## ▶️ Usage

Update the target URL in:

```
app/main.py
```

Example:

```python
url = "https://example.com"
```

Run:

```
python app/main.py
```

---

## 🧠 How it works

1. Scraper fetches website HTML
2. Removes scripts/styles
3. Extracts readable text
4. Sends text to Ollama model
5. Model returns a markdown summary

---

## ⚠️ Known Limitations

* Raw scraping may include noise (navigation, footer, etc.)
* Large pages can degrade LLM output quality
* No token limiting or chunking yet

---

## 💡 Notes

* Works best when Ollama runs on a stable local network IP (like your Mac Mini)
* Ensure firewall allows access to port `11434`
* Model choice (`3b` vs `7b`) impacts quality vs speed

---

## 📜 License

MIT (or your choice)

---
