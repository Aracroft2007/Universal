import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os


class WebAggregator:
    def _init_(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        self.results = []

    def fetch_tech_news(self):
        """Example: Scraping a tech site (e.g., BBC Tech)"""
        url = "https://www.bbc.com/news/technology"
        response = requests.get(url, headers=self.headers)
        soup = BeautifulSoup(response.text, 'html.parser')

        # This selector targets headline elements
        headlines = soup.find_all('h2')
        for h in headlines[:10]:  # Top 10
            self.results.append({
                'Source': 'BBC Tech',
                'Title': h.get_text(strip=True),
                'Timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

    def save_to_file(self):
        if not self.results:
            print("No data found!")
            return

        df = pd.DataFrame(self.results)
        filename = f"scraped_data_{datetime.now().strftime('%Y%m%d')}.csv"
        df.to_csv(filename, index=False)
        print(f"Success! Data saved to {filename}")


if _name_ == "_main_":
    scraper = WebAggregator()
    print("Starting scrape...")
    scraper.fetch_tech_news()
    scraper.save_to_file()
