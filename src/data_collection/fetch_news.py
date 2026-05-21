import requests
import pandas as pd
from dotenv import load_dotenv
import os

# load env variables
load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")

url = "https://newsapi.org/v2/everything"

params = {
    "q": "bitcoin OR ethereum OR crypto",
    "language": "en",
    "sortBy": "publishedAt",
    "pageSize": 100,
    "apiKey": API_KEY
}

response = requests.get(url, params=params)

print("Status:", response.status_code)

data = response.json()

if data["status"] == "ok":
    articles = data["articles"]

    news = []

    for article in articles:
        news.append({
            "headline": article["title"],
            "source": article["source"]["name"],
            "published": article["publishedAt"]
        })

    df = pd.DataFrame(news)

    df.to_csv("data/raw/crypto_news_raw.csv", index=False)

    print("Saved successfully!")
    print(df.head())

else:
    print(data)