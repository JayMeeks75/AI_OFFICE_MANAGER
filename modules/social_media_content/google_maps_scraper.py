"""
Google Maps Lead Mining Engine
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def scrape_google_maps(keyword, city, max_results=50):

    search = f"{keyword} {city}"

    url = f"https://www.google.com/maps/search/{search.replace(' ', '+')}"

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    print("\nOpening Google Maps...\n")

    driver.get(url)

    time.sleep(5)

    businesses = []

    listings = driver.find_elements(By.CSS_SELECTOR, "div.Nv2PK")

    count = 0

    for listing in listings:

        if count >= max_results:
            break

        try:
            listing.click()
            time.sleep(2)
        except:
            continue

        name = ""
        rating = ""
        reviews = ""
        category = ""
        address = ""
        phone = ""
        website = ""
        maps_url = driver.current_url

        try:
            name = driver.find_element(By.CSS_SELECTOR, "h1.DUwDvf").text
        except:
            pass

        try:
            rating = driver.find_element(By.CSS_SELECTOR, "div.F7nice span").text
        except:
            pass

        try:
            reviews = driver.find_element(By.CSS_SELECTOR, "div.F7nice span:nth-child(2)").text
        except:
            pass

        try:
            category = driver.find_element(By.CSS_SELECTOR, "button.DkEaL").text
        except:
            pass

        try:
            address = driver.find_element(By.CSS_SELECTOR, "button[data-item-id='address']").text
        except:
            pass

        try:
            phone = driver.find_element(By.CSS_SELECTOR, "button[data-item-id='phone']").text
        except:
            pass

        try:
            website = driver.find_element(By.CSS_SELECTOR, "a[data-item-id='authority']").get_attribute("href")
        except:
            pass

        businesses.append({
            "name": name,
            "rating": rating,
            "reviews": reviews,
            "category": category,
            "address": address,
            "phone": phone,
            "website": website,
            "google_maps_url": maps_url
        })

        print(f"Collected: {name}")

        count += 1

    driver.quit()

    print(f"\nCollected {len(businesses)} businesses\n")

    return businesses