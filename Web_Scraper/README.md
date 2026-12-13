# Web Scraper

A small Python project that scrapes the text content of a website and uses a locally running Ollama model (Llama 3.2) to generate a short summary.

## Tech Stack
- Python
- uv
- Requests
- BeautifulSoup
- Ollama (Llama 3.2)

## Setup

1. Clone the repository:

```bash
git clone https://github.com/ayus28ayushi-ai/AI_practice_projects.git
cd Web_Scraper
```

2. Install dependencies:

```bash
uv sync
```

3. Make sure Ollama is installed and pull the model:

```bash
ollama pull llama3.2
```

4. Run the project:

```bash
uv run src/main.py
```

## How It Works

- Fetches the webpage using `requests`.
- Parses the HTML using BeautifulSoup.
- Extracts the webpage title and text.
- Sends the extracted content to Ollama for summarization.

## Note

This is a basic project built while learning web scraping and working with local LLMs.

---
***Author:*** Ayushi Singh

***GitHub profile:*** https://github.com/ayus28ayushi-ai