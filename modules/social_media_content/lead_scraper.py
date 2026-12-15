"""
Lead Exporter
"""

import csv
import os
from google_maps_scraper import scrape_google_maps


def scrape_businesses(keyword, city):

    return scrape_google_maps(keyword, city)


def save_leads(leads, folder):

    path = os.path.join(folder, "leads.csv")

    fieldnames = [
        "name",
        "rating",
        "reviews",
        "category",
        "address",
        "phone",
        "website",
        "google_maps_url"
    ]

    with open(path, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()

        for lead in leads:

            writer.writerow({
                "name": lead.get("name", ""),
                "rating": lead.get("rating", ""),
                "reviews": lead.get("reviews", ""),
                "category": lead.get("category", ""),
                "address": lead.get("address", ""),
                "phone": lead.get("phone", ""),
                "website": lead.get("website", ""),
                "google_maps_url": lead.get("google_maps_url", "")
            })

    print("Leads saved:", path)

    return path