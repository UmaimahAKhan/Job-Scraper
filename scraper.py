import requests
from bs4 import BeautifulSoup
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# Google Sheets connection
scope = [
"https://spreadsheets.google.com/feeds",
"https://www.googleapis.com/auth/drive"
]

creds = ServiceAccountCredentials.from_json_keyfile_name(
"credentials.json", scope
)

client = gspread.authorize(creds)

sheet = client.open("Job Scraper").sheet1

# Job search URL (fresh jobs last 24 hours)
url = "https://www.indeed.com/jobs?q=data+engineer&l=United+States&fromage=1"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.select(".job_seen_beacon")

for job in jobs:
    title = job.select_one("h2").text.strip()
    company = job.select_one(".companyName").text.strip()
    location = job.select_one(".companyLocation").text.strip()
    link = "https://indeed.com" + job.select_one("a")["href"]

    sheet.append_row([
        title,
        company,
        location,
        "Indeed",
        link,
        datetime.now().strftime("%Y-%m-%d")
    ])

print("Jobs added successfully")
