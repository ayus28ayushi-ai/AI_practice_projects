
# Multi-Model Conversation

A Python project that simulates a conversation between three different Large Language Models (LLMs), each having a distinct personality.

The models interact with one another over multiple rounds, generating responses based on the conversation history.

## Overview

This project explores how different LLMs respond to the same conversation when assigned different personalities.

Three models participate:

- **Llama 3.2:** An argumentative chatbot that challenges opinions and disagrees with others.
- **Phi-3:** A polite chatbot that tries to agree, find common ground, and maintain harmony.
- **Qwen 2.5:** An empathetic chatbot that is sensitive to the responses of others.

Each model maintains its own conversation history and receives messages from the other participants.

## Tech Stack

- Python
- Ollama – Running LLMs locally
- OpenAI Python SDK – Communicating with Ollama through its OpenAI-compatible API
- uv – Python package and project management

## Models Used

| Model | Ollama Model ID | Personality |
|---|---|---|
| Llama 3.2 | `llama3.2` | Argumentative |
| Phi-3 | `phi3` | Polite and agreeable |
| Qwen 2.5 | `qwen2.5:0.5b` | Empathetic |

## Project Structure

```text
Multi-model_conversation/
│
├── src/
│   └── multi_model_conversation/
│       ├── main.py
│       └── models.py
│
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Prerequisites

Before running the project, make sure you have:

1. Python installed.
2. [uv](https://docs.astral.sh/uv/) installed.
3. [Ollama](https://ollama.com/) installed.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ayus28ayushi-ai/AI_practice_projects.git
cd Multi-model_conversation
```

### 2. Install project dependencies

```bash
uv sync
```

### 3. Download the Ollama models

Run the following commands:

```bash
ollama pull llama3.2
ollama pull phi3
ollama pull qwen2.5:0.5b
```

### 4. Start Ollama

Make sure the Ollama service is running.

On Windows, Ollama generally runs in the background after installation.

You can verify the installed models using:

```bash
ollama list
```

### 5. Run the project

```bash
uv run python src/multi_model_conversation/main.py
```

## How It Works

1. Each model is assigned a unique system prompt defining its personality.
2. Initial messages are provided to all three models.
3. The first model generates a response using the conversation history.
4. The second model receives the conversation and generates its response.
5. The third model responds based on the messages exchanged by the other two models.
6. This process repeats for a predefined number of rounds.

The conversation is maintained through separate message histories for each model.

 ---
***Author:*** Ayushi Singh

***GitHub profile:*** https://github.com/ayus28ayushi-ai