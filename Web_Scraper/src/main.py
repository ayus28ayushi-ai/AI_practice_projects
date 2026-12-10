import ollama
from scraper import fetch_website_contents
from prompts import messages_for

def summerize(url):
    website = fetch_website_contents(url)
    response = ollama.chat(
        model = "llama3.2",
        messages= messages_for(website)
    )
    return response.message.content

def display_summary(url):
    summary = summerize(url)
    print(summary)

display_summary("https://en.wikipedia.org/wiki/Tree_swallow")
