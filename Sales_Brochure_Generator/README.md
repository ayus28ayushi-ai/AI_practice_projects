
# Sales Brochure Generator

A Python project that scrapes a company's website, uses a locally running LLM through Ollama to identify relevant pages, and generates a short company brochure in Markdown.

## How It Works

1. **Scrape the Website:** `requests` downloads the landing page and `BeautifulSoup` extracts its text and links.
2. **Select Relevant Links:** Llama 3.2, running locally through Ollama, chooses pages that may contain useful company information, such as About, Careers, and product pages.
3. **Collect Page Content:** The scraper fetches the selected pages and combines their text.
4. **Generate the Brochure:** The model uses the collected content and brochure system prompt to write a Markdown brochure.
5. **Stream and Save:** The response is streamed to the terminal and saved as a `.md` file.

## Tech Stack

- Python
- Ollama
- Llama 3.2
- OpenAI Python SDK
- BeautifulSoup4
- Requests
- uv

## Requirements

- Python installed
- uv package manager
- Ollama installed and running
- Llama 3.2 model downloaded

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

Alternatively, install dependencies using:

```bash
uv add openai requests beautifulsoup4 ipython
```

### 3. Download the Ollama model

```bash
ollama pull llama3.2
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
uv run python src/sales_brochure_generator/main.py
```

The current example generates a brochure for Hugging Face.

To generate a brochure for another company, change the function call at the bottom of `main.py`:

```python
stream_brochure("Company Name", "https://company-website.com")
```

## Output

The generated brochure is automatically saved as a Markdown file in the project root.

Example:

```text
huggingface_brochure.md
```

You can open the generated file in VS Code or any Markdown viewer.

## Project Structure

```text
Sales_Brochure_Generator/
│
├── src/
│   └── sales_brochure_generator/
│       ├── main.py
│       ├── prompts.py
│       └── scraper.py
│
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

## Notes and Limitations

- Some websites may block automated requests or be inaccessible.
- Failed website requests should be handled gracefully.
- LLM-generated information may contain inaccuracies. Verify statistics, partnerships, customer references, and other claims before publishing.
- The current implementation relies on website text and does not guarantee that every relevant page will be discovered.

---

***Author:*** Ayushi Singh

***GitHub profile:*** https://github.com/ayus28ayushi-ai