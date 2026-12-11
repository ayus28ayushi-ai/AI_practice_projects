from bs4 import BeautifulSoup
import requests

headers= {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

def fetch_website_contents(url):
    # get the response from the website
    response = requests.get(url, headers=headers)
   #parsing and extracting the text from the response
    soup = BeautifulSoup(response.content, "html.parser")

    #getting the title
    title = soup.title.string if soup.title else "Title Not Found"

    # getting contents of the body and removing the irrelevent stuff
    if soup.body:
        for irr in soup.body(["scripts", "style","img", "input"]):
            irr.decompose()
        text = soup.body.get_text(separator="\n", strip=True)

    else:
        text = ""
    return (title + text)[:5000]
        

def fetch_website_links(url):
    response = requests.get(url, headers = headers)
    soup = BeautifulSoup(response.content, "html.parser")
    links = [link.get("href") for link in soup.find_all("a")]
    return [link for link in links if link]