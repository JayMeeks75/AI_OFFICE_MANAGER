"""
AI SOCIAL MEDIA AGENCY OS
Main Application
"""

import os
import sys
import datetime
import pandas as pd

import engines.prospecting_engine as prospecting_engine
import engines.audit_engine
import topic_generator
import post_generator
import image_prompt_generator
import lead_scraper
import outreach_generator
import calendar_builder

from engines.prospecting_engine import run_prospecting_mode
from website_scraper import scrape_site
from topic_generator import generate_topics
from post_generator import generate_post
from image_prompt_generator import generate_image_prompt
from calendar_builder import build_calendar
from exporter import export_marketing_files, export_outreach
from lead_scraper import scrape_businesses, save_leads
from outreach_generator import generate_outreach_email
from hot_reload import start_hot_reload
from engines.maps_scraper import run_maps_scraper
from engines.maps_scraper import scrape_google_maps


MAX_POSTS = 30
BASE_OUTPUT = "output"


# --------------------------------
# Create timestamp run folder
# --------------------------------
def create_run_folder(mode):

    timestamp = datetime.datetime.now().strftime("%m.%d.%Y.%H%M%S")

    folder = os.path.join(BASE_OUTPUT, mode, timestamp)

    os.makedirs(folder, exist_ok=True)

    return folder


# --------------------------------
# Clean topic list
# --------------------------------
def clean_topics(raw_topics):

    topics = []

    if isinstance(raw_topics, list):

        for item in raw_topics:

            if isinstance(item, dict):

                topic = item.get("topic")

                if topic:
                    topics.append(topic)

            elif isinstance(item, str):
                topics.append(item)

        return topics

    lines = raw_topics.split("\n")

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if "." in line:

            parts = line.split(".", 1)

            if parts[0].isdigit():
                line = parts[1].strip()

        topics.append(line)

    return topics
    
# --------------------------------
# MODE 1
# Generate Marketing Content
# --------------------------------
def run_content_generator():

    run_folder = create_run_folder("content")

    print("\nOUTPUT FOLDER:", run_folder)

    business_input = input("Business Website OR Business Name: ").strip()
    city = input("City: ").strip()

    platform = input(
        "Platform (facebook / instagram / linkedin / tiktok): "
    ).strip().lower()

    event = input("Event / Promotion (optional): ").strip()

    site_info = None

    if "." in business_input:

        website = business_input

        if not website.startswith("http"):
            website = "https://" + website

        print("\nSCRAPING WEBSITE...\n")

        site_info = scrape_site(website)

    else:

        site_info = f"{business_input} located in {city}. Promotion: {event}"

    if not site_info:

        print("Failed to gather business information")
        return

    print("\nGENERATING TOPICS...\n")

    raw_topics = generate_topics(site_info, city)

    topics = clean_topics(raw_topics)

    topics = topics[:MAX_POSTS]

    posts = []

    for i, topic in enumerate(topics, start=1):

        print(f"Generating post {i}/{len(topics)}")

        try:

            post_data = generate_post(topic, city, platform)

            image_prompt = generate_image_prompt(topic, city)

            posts.append({
                "day": i,
                "topic": topic,
                "post": post_data.get("post", ""),
                "caption": post_data.get("caption", ""),
                "hashtags": ",".join(post_data.get("hashtags", [])),
                "image_prompt": image_prompt
            })

        except Exception as e:

            print("Post failed:", e)

    if not posts:

        print("No posts generated")
        return

    print("\nBUILDING CALENDAR...\n")

    calendar_file = build_calendar(posts, run_folder)

    print("\nEXPORTING FILES...\n")

    files = export_marketing_files(posts, run_folder)

    for f in files:
        print("Generated:", f)

    print("Calendar:", calendar_file)


# --------------------------------
# MODE 2
# Scrape Leads
# --------------------------------
def run_lead_scraper():

    run_folder = create_run_folder("leads")

    keyword = input("Business type: ")
    city = input("City: ")

    leads = scrape_businesses(keyword, city)

    save_leads(leads, run_folder)

    print(f"{len(leads)} leads saved")


# --------------------------------
# MODE 3
# Outreach Emails
# --------------------------------

def run_outreach():

    run_folder = create_run_folder("outreach")

    leads_file = input("Path to leads.csv: ")

    df = pd.read_csv(leads_file)

    emails = []

    for _, row in df.iterrows():

        email = generate_outreach_email(
            row["business"],
            "your area"
        )

        emails.append(email)

    export_outreach(emails, run_folder)

    print("Emails generated")

# -------------------------------------------------
# MODE 4
# Website Audit
# -------------------------------------------------
    
def run_website_audit():

    run_folder = create_run_folder("audit")

    website = input("Website URL: ").strip()

    if not website.startswith("http"):
        website = "https://" + website

    print("\nSCRAPING WEBSITE...\n")

    site_text = scrape_site(website)

    if not site_text:
        print("Failed to scrape website")
        return

    audit_results = []

    site_lower = site_text.lower()

    # Simple marketing checks
    if "contact" not in site_lower:
        audit_results.append("Missing contact page")

    if "service" not in site_lower:
        audit_results.append("Services not clearly described")

    if "facebook" not in site_lower and "instagram" not in site_lower:
        audit_results.append("No social media links detected")

    if len(site_text) < 2000:
        audit_results.append("Low website content (possible weak SEO)")

    report_path = os.path.join(run_folder, "website_audit.txt")

    with open(report_path, "w", encoding="utf-8") as f:

        f.write("WEBSITE MARKETING AUDIT\n\n")
        f.write(f"Website: {website}\n\n")

        if audit_results:

            f.write("Issues Found:\n\n")

            for issue in audit_results:
                f.write(f"- {issue}\n")

        else:
            f.write("No major issues detected\n")

    print("\nAudit complete")
    
# -------------------------------------------------
# MODE 5
# Auto Prospecting Engine
# -------------------------------------------------
def run_prospecting_mode(keyword, city, run_folder):

    print(f"\nStarting prospecting for {keyword} in {city}")

    leads = scrape_google_maps(keyword, city)

    if not leads:
        print("No leads found")
        return

    results = []

    for lead in leads:

        website = lead.get("website", "")

        audit_result = ""

        if website:
            try:
                audit_result = run_audit(website)
            except Exception as e:
                audit_result = f"audit failed: {e}"

        outreach = generate_outreach(lead.get("name", ""), website)

        lead["audit"] = audit_result
        lead["outreach"] = outreach

        results.append(lead)

    save_results(results, run_folder)

    print("\nProspecting complete")

# --------------------------------
# MAIN MENU
# --------------------------------
def main():

    modules = [
        topic_generator,
        post_generator,
        image_prompt_generator,
        lead_scraper,
        outreach_generator,
        calendar_builder,
        prospecting_engine,
        engines.audit_engine
    ]

    observer = start_hot_reload(modules)

    try:

        while True:

            os.system("cls" if os.name == "nt" else "clear")

            print("""
    AI SOCIAL MEDIA AGENCY OS

    1 Generate Social Media Content
    2 Find Business Leads
    3 Generate Outreach Emails
    4 Run Website Audit
    5 Auto Prospecting Engine
    6 Google Maps Scraper

    7 Exit
    """)

            mode = input("Choice (1-6): ").strip()

            if mode == "1":
                run_content_generator()

            elif mode == "2":
                run_lead_scraper()

            elif mode == "3":
                run_outreach()

            elif mode == "4":
                run_website_audit()

            elif mode == "5":

                keyword = input("Business type: ").strip()
                city = input("City: ").strip()

                from datetime import datetime
                
                run_folder = os.path.join(
                    "output",
                    "prospecting",
                    f"{keyword}_{city}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                )

                run_prospecting_mode(keyword, city, run_folder)

            elif mode == "6":
                run_maps_scraper()
                               
            elif mode == "7":
                print("Exiting...")
                break

            else:
                print("Invalid option")

    finally:

        observer.stop()
        observer.join()


if __name__ == "__main__":
    main()