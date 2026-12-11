from openai import OpenAI
from scraper import fetch_website_contents, fetch_website_links
from prompts import link_system_prompts, brochure_system_prompt
import json
import requests
from IPython.display import display, Markdown, update_display

OLLAMA_BASE_URL = "http://localhost:11434/v1"

ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

def get_links_user_prompt(url):
    user_prompt = f"""
Here is the list of links on the website {url} -
Please decide which of these are relevant web links for a brochure about the company, 
respond with the full https URL in JSON format.
Do not include Terms of Service, Privacy, email links.

Links (some might be relative links):

"""
    links = fetch_website_links(url)
    user_prompt += "\n".join(links)
    return user_prompt

def select_relevant_links(url):
    #select relevant links for the url using the model
    response = ollama.chat.completions.create(
        model="llama3.2",
        reasoning_effort="none",
        messages=[
            {"role": "system", "content": link_system_prompts},
            {"role": "user", "content": get_links_user_prompt(url)}
        ], 
        response_format={"type": "json_object"}
    )
    result = response.choices[0].message.content
    links= json.loads(result)
    print(f"found {len(links['links'])} relevant links")
    return links

def fetch_page_and_all_relevant_links(url):
    contents = fetch_website_contents(url)
    links = select_relevant_links(url)

    result = f'LANDING PAGE: \n\n{contents}\nRELEVANT LINKS:\n'
    for link in links['links']:
        print(f"fetching: {link['url']}")
        try:
            result += f"\n\nLink: {link['type']}\n"
            result += fetch_website_contents(link["url"])
        except requests.exceptions.RequestException as e:
            print(f"Skipping inaccessible link: {link['url']}")
        continue
    return result

def get_brochure_user_prompt(company_name, url):
    user_prompt = f"""
You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages;
use this information to build a short brochure of the company in markdown without code blocks.\n\n
"""
    user_prompt+= fetch_page_and_all_relevant_links(url)
    user_prompt= user_prompt[:5000]
    return user_prompt

def stream_brochure(company_name, url):
    stream = ollama.chat.completions.create(
        model="llama3.2",
        reasoning_effort="none",
        messages=[
            {"role": "system", "content": brochure_system_prompt},
            {"role": "user", "content": get_brochure_user_prompt(company_name, url)}
        ],
        stream= True
    )
    response = ""
     
    for chunk in stream:
        content = chunk.choices[0].delta.content or ''
        response += content
        print(content, end='', flush=True)
    print()

    filename = f"{company_name.lower().replace(' ', "_")}_brochure.md"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(response)
    print(f"\nBrochure saved as {filename}")
stream_brochure("HuggingFace", "https://huggingface.co")