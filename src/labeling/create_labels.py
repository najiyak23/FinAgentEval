import pandas as pd
from transformers import pipeline

print("Loading Hugging Face model...")

# load sentiment model
classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

print("Model loaded!")

# load news data
df = pd.read_csv("data/raw/crypto_news_raw.csv")


# convert sentiment -> trading label
def get_label(text):
    result = classifier(text)[0]

    sentiment = result["label"].lower()
    confidence = result["score"]

    if sentiment == "positive":
        signal = "BUY"
    elif sentiment == "negative":
        signal = "SELL"
    else:
        signal = "HOLD"

    return pd.Series([sentiment, confidence, signal])


# apply to every headline
df[["sentiment", "confidence", "label"]] = df["headline"].apply(get_label)

# save processed dataset
df.to_csv("data/processed/crypto_trading_dataset.csv", index=False)

print("\nSaved successfully!")
print(df.head())