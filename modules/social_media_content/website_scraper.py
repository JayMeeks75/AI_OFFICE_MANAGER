"""
WEBSITE SCRAPER
"""

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def get_page(url):

    try:
        r = requests.get(url, headers=HEADERS, timeout=15)

        if r.status_code == 200:
            return r.text

    except Exception:
        pass

    return None


def extract_text(html):

    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "noscript"]):
        tag.extract()

    text = soup.get_text(separator=" ")

    return " ".join(text.split())


def find_links(base_url, html):

    soup = BeautifulSoup(html, "html.parser")

    links = set()

    for a in soup.find_all("a", href=True):

        href = a["href"]

        if href.startswith("#"):
            continue

        url = urljoin(base_url, href)

        if urlparse(url).netloc == urlparse(base_url).netloc:
            links.add(url)

    return list(links)


def scrape_site(url, max_pages=5):

    visited = set()
    pages = [url]

    collected_text = []

    while pages and len(visited) < max_pages:

        current = pages.pop(0)

        if current in visited:
            continue

        visited.add(current)

        html = get_page(current)

        if not html:
            continue

        text = extract_text(html)

        collected_text.append(text)

        links = find_links(url, html)

        for link in links:
            if link not in visited and link not in pages:
                pages.append(link)

    final_text = " ".join(collected_text)

    return final_text[:10000]