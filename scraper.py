import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Abhi testing ke liye 4 assessment pages
urls = [
    "https://www.shl.com/products/assessments/personality-assessment/shl-occupational-personality-questionnaire-opq/",
    "https://www.shl.com/products/assessments/personality-assessment/shl-motivation-questionnaire-mq/",
    "https://www.shl.com/products/assessments/behavioral-assessments/global-skills-assessment-gsa/",
    "https://www.shl.com/products/assessments/cognitive-assessments/"
]

data = []

for url in urls:

    print(f"Scraping: {url}")

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    # Title
    title = soup.find("h1")
    title = title.get_text(strip=True) if title else "Not Found"

    # Description
    paragraphs = []

    for p in soup.find_all("p"):
        text = p.get_text(" ", strip=True)

        # Browser warning ignore
        if "modern browser" in text.lower():
            continue
        if "cannot guarantee" in text.lower():
            continue

        if len(text) > 40:
            paragraphs.append(text)

    description = "\n".join(paragraphs[:5])

    data.append({
        "Title": title,
        "Description": description,
        "URL": url
    })

df = pd.DataFrame(data)

df.to_csv("shl_assessments.csv", index=False, encoding="utf-8")

print("\nDone ✅")
print(df)