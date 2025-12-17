from bs4 import BeautifulSoup

def extract_visible_text(html: str) -> str: # primeste html si imi intoarce textul in sine
    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose() # sterg din tree tot ce nu ma intereseaza

    container = soup.find("article") or soup.find("main") or soup.body or soup # de unde se extrage testul in mod normal
    text = container.get_text(separator = " ", strip = True) # textul, dar cu spatii intre fragmente
    return " ".join(text.split()) # impart in cuvinte
