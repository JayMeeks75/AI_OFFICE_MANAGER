"""
Website Audit Engine
Compatible with SOCIAL_media_content_generator
"""

import os
from website_scraper import scrape_site


def run_audit_engine(url, output_folder):

    print("\nRUNNING WEBSITE AUDIT\n")

    if not url.startswith("http"):
        url = "https://" + url

    site_text = scrape_site(url)

    if not site_text:

        print("Failed to scrape website")

        return None

    site_lower = site_text.lower()

    issues = []

    # Basic marketing checks
    if "contact" not in site_lower:
        issues.append("No clear contact page detected")

    if "service" not in site_lower:
        issues.append("Services not clearly described")

    if "facebook" not in site_lower and "instagram" not in site_lower:
        issues.append("No social media links detected")

    if "blog" not in site_lower:
        issues.append("No blog or content marketing detected")

    if len(site_text) < 2000:
        issues.append("Low page content (possible weak SEO)")

    report_path = os.path.join(output_folder, "website_audit.txt")

    with open(report_path, "w", encoding="utf-8") as f:

        f.write("WEBSITE MARKETING AUDIT\n\n")
        f.write(f"Website: {url}\n\n")

        if issues:

            f.write("Issues Found:\n\n")

            for issue in issues:
                f.write(f"- {issue}\n")

        else:

            f.write("No major marketing issues detected\n")

    print("Audit report generated:", report_path)

    return report_path