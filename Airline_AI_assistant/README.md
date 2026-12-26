# Airline AI Assistant 

A basic AI-powered airline customer support chatbot built using Python, Gradio, Ollama, SQLite, and LLM tool calling.

This is a learning project focused on exploring LLM integration, function calling, database interaction, and building interactive AI applications.

## Features

- Interactive chatbot interface using Gradio.
- Local LLM integration using Ollama.
- Function calling to retrieve flight ticket prices.
- Function calling to insert and update ticket prices.
- SQLite database for storing and managing ticket prices.
- Conversation history support.

## Tech Stack

- **Python** – Core application logic
- **Ollama** – Running local language models
- **Gradio** – Chat interface
- **SQLite** – Database management
- **OpenAI Python SDK** – OpenAI-compatible API interaction

## Project Structure

```text
Airline_AI_assistant/
├── src/
│   └── airline_ai_assistant/
│       ├── __init__.py
│       ├── db.py
│       ├── main.py
│       ├── model.py
│       ├── prompts.py
│       └── tools.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone git@github.com:ayus28ayushi-ai/AI_practice_projects.git
cd Airline_AI_assistant
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Set up Ollama

Make sure Ollama is installed and running.

Pull a model:

```bash
ollama pull llama3.2
```

### 4. Run the application

```bash
uv run python src/airline_ai_assistant/main.py
```

Open `http://127.0.0.1:7860` in your browser.

---

***Author:*** Ayushi Singh

***GitHub profile:*** https://github.com/ayus28ayushi-ai