import ollama
from scraper import fetch_website_contents
from prompts import messages_for
from openai import OpenAI

OLLAMA_BASE_URL = "http://localhost:11434/v1"

ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')


def summerize(url):
    website = fetch_website_contents(url)
    response = ollama.chat.completions.create(model="llama3.2",messages= messages_for(website) )
    return response.choices[0].message.content

# def summerize(url):
#     website = fetch_website_contents(url)
#     response = ollama.chat(
#         model = "llama3.2",
#         messages= messages_for(website)
#     )
#     return response.message.content

def display_summary(url):
    summary = summerize(url)
    print(summary)

display_summary("https://en.wikipedia.org/wiki/Tree_swallow")
