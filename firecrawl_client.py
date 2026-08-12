import requests
from config import BASE_URL, SCRAPE_ENDPOINT


class FireCrawlClient:

    def __init__(self):
        self.base_url = BASE_URL

    def scrape(self, website_url):
        print(f"sending request to scrape {website_url}")
        url = f"{self.base_url}{SCRAPE_ENDPOINT}"
        payload = {"url": website_url}
        headers = {"Content-Type": "application/json"}

        response = requests.post(url, json=payload, headers=headers)

        response.raise_for_status()

        print("Response received")

        return response.json()
