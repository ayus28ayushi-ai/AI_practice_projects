# Sales Brochure Generator

A Python project that scrapes a company's website, uses locally running LLMs through Ollama to identify relevant pages, and generates a short company brochure in Markdown.

---

![Sales Brochure Generator Interface](src/sales_brochure_generator/image.png)

---

## How It Works

1. **Scrape the Website:** `requests` downloads the landing page and `BeautifulSoup` extracts its text and links.
2. **Select Relevant Links:** The selected LLM chooses pages that may contain useful company information, such as About, Careers, and product pages.
3. **Collect Page Content:** The scraper fetches the selected pages and combines their text.
4. **Generate the Brochure:** The model uses the collected content and brochure system prompt to write a Markdown brochure.
5. **Stream and Save:** The response is streamed through the Gradio interface and saved as a `.md` file.

## Tech Stack

- Python
- Ollama
- Phi-3
- Llama 3.2
- Qwen 2.5 (0.5B)
- OpenAI Python SDK
- BeautifulSoup4
- Requests
- Gradio
- uv

## Requirements

- Python installed
- uv package manager
- Ollama installed and running
- At least one supported Ollama model downloaded

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/ayus28ayushi-ai/AI_practice_projects.git
cd Sales_Brochure_Generator
```

### 2. Install dependencies

```bash
uv sync
```


### 3. Download the Ollama models

```bash
ollama pull phi3
ollama pull llama3.2
ollama pull qwen2.5:0.5b
```

Make sure Ollama is running:

```bash
ollama serve
```

The project connects to Ollama through its OpenAI-compatible API at:

`http://localhost:11434/v1`

## Run the Project

From the project root, execute:

```bash
uv run python src/sales_brochure_generator/ui.py
```

This launches the Gradio interface in your browser.

Enter the company name, website URL, and select one of the three available models to generate a brochure.

## Output

The generated brochure is automatically saved as a Markdown file in the project root.

Example:

```text
hugging_face_brochure.md
```

You can open it in VS Code or any Markdown viewer.

## Project Structure

```text
Sales_Brochure_Generator/
│
├── src/
│   └── sales_brochure_generator/
│       ├── image.png
│       ├── hugging_face_brochure.md
│       ├── models.py
│       ├── prompts.py
│       ├── scraper.py
│       └── ui.py
│
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

## Notes and Limitations

- Some websites may block automated requests or be inaccessible.
- The current implementation relies on website text and does not guarantee that every relevant page will be discovered.
- LLM-generated information may contain inaccuracies. Verify statistics, partnerships, customer references, and other claims before publishing.

---

**Author:** Ayushi Singh

**GitHub profile:** https://github.com/ayus28ayushi-ai