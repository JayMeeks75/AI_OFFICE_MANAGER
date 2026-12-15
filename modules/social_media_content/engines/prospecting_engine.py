import os
import csv
from datetime import datetime

from lead_scraper import scrape_google_maps
from engines.audit_engine import run_audit_engine
from outreach_generator import generate_outreach_email
from engines.maps_scraper import scrape_google_maps

OUTPUT_DIR = "prospects"


def run_prospecting_mode():

    business_type = input("Business type: ").strip()
    city = input("City: ").strip()

    leads = scrape_google_maps(business_type, city)

    if not leads:
        print("No leads found")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    folder = os.path.join(OUTPUT_DIR, f"{business_type}_{city}_{timestamp}")

    os.makedirs(folder, exist_ok=True)

    csv_path = os.path.join(folder, "prospects.csv")

    rows = []

    for lead in leads:

        name = lead.get("name")
        website = lead.get("website")

        print(f"\nProcessing: {name}")

        audit_result = ""

        if website:
            try:
                audit_result = run_audit(website)
            except Exception as e:
                audit_result = f"audit failed: {e}"

        outreach = generate_outreach(name, website)

        rows.append({
            "name": name,
            "website": website,
            "audit": audit_result,
            "outreach": outreach
        })

    with open(csv_path, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=["name", "website", "audit", "outreach"]
        )

        writer.writeheader()

        for row in rows:
            writer.writerow(row)

    print("\nSaved results to:", csv_path)