OLLAMA_BASE_URL="http://localhost:11434/v1"

from openai import OpenAI

ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

