import requests
from bs4 import BeautifulSoup
import pandas as pd
import json

URL = "https://realpython.github.io/fake-jobs/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

jobs_data = []

try:
    response = requests.get(URL, headers=headers)
    response.raise_for_status()
except requests.exceptions.RequestException as error:
    print(f"Error fetching website: {error}")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

job_cards = soup.find_all("div", class_="card-content")

for job in job_cards:
    title = job.find("h2", class_="title").text.strip()
    company = job.find("h3", class_="company").text.strip()
    location = job.find("p", class_="location").text.strip()
    date_posted = job.find("time").text.strip()

    links = job.find_all("a")
    job_link = links[1]["href"] if len(links) > 1 else "N/A"

    if "python" in title.lower():
        jobs_data.append({
            "Title": title,
            "Company": company,
            "Location": location,
            "Date Posted": date_posted,
            "Job Link": job_link
        })

df = pd.DataFrame(jobs_data)

df.to_csv("jobs.csv", index=False)

with open("jobs.json", "w", encoding="utf-8") as file:
    json.dump(jobs_data, file, indent=4)

print("Job scraping completed successfully.")
print(f"Total Python jobs found: {len(jobs_data)}")
print("Data saved to jobs.csv and jobs.json")