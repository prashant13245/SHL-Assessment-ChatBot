import requests
from bs4 import BeautifulSoup

url = "https://www.shl.com/products/assessments/personality-assessment/shl-occupational-personality-questionnaire-opq/"

headers = {"User-Agent": "Mozilla/5.0"}

html = requests.get(url, headers=headers).text

soup = BeautifulSoup(html, "html.parser")

# Sirf h1 aur p tags dekho
for tag in soup.find_all(["h1", "h2", "p"]):
    text = tag.get_text(strip=True)
    if len(text) > 30:
        print("=" * 60)
        print(text)