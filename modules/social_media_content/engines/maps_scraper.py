"""
Google Maps Lead Scraper
Used for prospecting businesses in a city.
"""

import requests
from bs4 import BeautifulSoup


def scrape_google_maps(keyword, city):

    query = f"{keyword} {city}"

    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    r = requests.get(url, headers=headers)

    soup = BeautifulSoup(r.text, "html.parser")

    results = []

    for g in soup.select(".VkpGBb"):

        name = g.select_one(".dbg0pd")

        address = g.select_one(".rllt__details")

        if name:
            results.append({
                "name": name.text.strip(),
                "address": address.text.strip() if address else "",
                "keyword": keyword,
                "city": city
            })

    return results


def run_maps_scraper(keyword: str, city: str):

    print(f"\n🔎 Searching Google Maps for: {keyword} in {city}")

    leads = scrape_google_maps(keyword, city)

    print(f"Found {len(leads)} businesses\n")

    for i, lead in enumerate(leads, 1):

        print(f"{i}. {lead['name']}")
        print(f"   {lead['address']}")
        print()

    return leads