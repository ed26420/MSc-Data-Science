import json
import requests
from bs4 import BeautifulSoup


URL = "https://realpython.github.io/fake-jobs/"
KEYWORD = "Data Scientist"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Essex University Student Academic Web Scraping Assignment; Python-Requests)"
}

response = requests.get(URL, headers=HEADERS, timeout=10)
response.raise_for_status()

# 2. PROCESSING & PARSING: Parse HTML with BeautifulSoup
webdata = BeautifulSoup(response.text, "html.parser")
job_cards = webdata.find_all("div", class_="card-content")

matched_jobs = []

for card in job_cards:
    title_el = card.find("h2", class_="title")
    company_el = card.find("h3", class_="company")
    location_el = card.find("p", class_="location")
    date_el = card.find("time")
    apply_links = card.find_all("a", class_="card-footer-item")

    title = title_el.get_text(strip=True) if title_el else ""

    if KEYWORD.lower() in title.lower():
        apply_url = apply_links[1]["href"] if len(apply_links) > 1 else ""
        matched_jobs.append({
            "title": title,
            "company": company_el.get_text(strip=True) if company_el else "N/A",
            "location": location_el.get_text(strip=True) if location_el else "N/A",
            "date_posted": date_el.get_text(strip=True) if date_el else "N/A",
            "apply_url": apply_url
        })

output_data = {
    "search_keyword": KEYWORD,
    "source_url": URL,
    "total_results": len(matched_jobs),
    "results": matched_jobs
}

output_filename = "data_scientist_jobs.json"
with open(output_filename, "w", encoding="utf-8") as json_file:
    json.dump(output_data, json_file, indent=4, ensure_ascii=False)

print(f"Scraped {len(matched_jobs)} record(s) and saved to '{output_filename}'.")