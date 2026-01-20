import requests
import json
import os
from datetime import datetime

TOKEN = os.getenv("GITHUB_TOKEN")
URL = "https://api.github.com/events"
OUTPUT_DIR = "data/raw"
TIMESTAMP = datetime.now().strftime("%Y-%m-%d")
FILENAME = f"{OUTPUT_DIR}/github_events_{TIMESTAMP}.json"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "appplication/vnd.github.json",
    "X-GitHub-Api-Version": "2022-11-28"
}

print(f" Requesting data from {URL}")
response = requests.get(URL, headers=headers)

result = response.raise_for_status()

# 2. CAPTURE THE DATA
data = response.json()

# 3. SAVE THE DATA TO A FILE
with open(FILENAME, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print(f"✅ Successfully saved {len(data)} events to {FILENAME}")





