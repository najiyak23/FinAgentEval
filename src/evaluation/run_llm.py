import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv
import os
import time

print("Starting script...")

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

df = pd.read_csv("data/processed/crypto_trading_dataset.csv").head(20)

print("Rows loaded:", len(df))


def ask_llm(headline):
    prompt = f"""
You are a crypto trading assistant.

Read this headline:
"{headline}"

Output ONLY one word:
BUY or SELL or HOLD
"""

    try:
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        result = response.choices[0].message.content

        if result is None:
            return "ERROR"

        return result.strip().upper()

    except Exception as e:
        print("Error:", e)
        return "ERROR"


predictions = []

for i, headline in enumerate(df["headline"]):
    print(f"Processing {i+1}/{len(df)}")
    pred = ask_llm(headline)
    predictions.append(pred)
    time.sleep(1)

df["llm_prediction"] = predictions

df.to_csv("results/llm_predictions.csv", index=False)

print("Saved successfully!")