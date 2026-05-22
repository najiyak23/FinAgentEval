# FinAgentEval: AI Evaluation Framework for Crypto Trading Decisions

## Project Overview
FinAgentEval is an end-to-end AI evaluation framework developed to assess whether a Large Language Model (LLM) can interpret cryptocurrency-related news headlines and generate appropriate trading decisions in the form of **BUY**, **SELL**, or **HOLD** recommendations. The project simulates a real-world financial AI evaluation pipeline where the model receives market-related text input, generates a decision, and is statistically evaluated against a benchmark dataset.

---

## Objectives
- Build an end-to-end LLM evaluation framework for financial decision-making.
- Collect real-time cryptocurrency news data.
- Create a labeled benchmark dataset using sentiment-assisted classification.
- Generate LLM-based trading predictions.
- Evaluate model performance using statistical metrics.
- Analyze model weaknesses and failure patterns.

---

## Methodology

This project was developed as an **end-to-end AI evaluation framework** to assess whether a **Large Language Model (LLM)** can interpret **cryptocurrency news headlines** and generate appropriate trading decisions in the form of **BUY**, **SELL**, or **HOLD** recommendations. Real-time cryptocurrency news headlines were collected using **NewsAPI** to create a **financial text dataset** representing current market signals and trading-related information. To construct a **benchmark dataset**, **sentiment analysis** was performed on the collected headlines using **transformer-based models** from **Hugging Face**, which assisted in categorizing each headline into one of the three trading decision classes. These labeled outputs were treated as the **ground-truth dataset** for subsequent model evaluation.

The labeled dataset was then passed to a **Large Language Model** through **OpenRouter API** using a controlled **prompt-engineering approach**, where the model was instructed to generate exactly one trading decision for each headline. The predicted outputs were compared with the ground-truth labels using **statistical classification metrics** implemented in **Scikit-learn**, including **accuracy**, **precision**, **recall**, and **F1-score**, to quantitatively evaluate reasoning performance. A **confusion matrix** was further generated to identify **class-level prediction errors** and **misclassification patterns**, revealing that the model performed better on strong positive and negative market signals while struggling with ambiguous **HOLD** decisions. The final outcome was a **reusable evaluation framework** for benchmarking **LLM reasoning**, **consistency**, and **performance** in **financial decision-making applications**.

---

## Results
The model achieved the following evaluation metrics:

- **Accuracy:** 50%
- **Macro F1 Score:** 0.44
- **Weighted F1 Score:** 0.55

### Key Findings
- The model performed relatively well on clear positive (**BUY**) and negative (**SELL**) market signals.
- Significant confusion was observed in predicting **HOLD**, indicating difficulty handling neutral or ambiguous financial information.
- Class imbalance in the dataset impacted overall performance and highlighted the importance of robust evaluation methods.

---

## Tech Stack
- Python
- Pandas
- Scikit-learn
- Hugging Face Transformers
- OpenRouter API
- NewsAPI
- VS Code
- Git & GitHub

---

## Future Improvements
- Compare multiple LLMs (Gemini, OpenAI, Ollama, OpenRouter).
- Evaluate different prompting strategies such as Chain-of-Thought.
- Expand dataset size for improved reliability.
- Add confidence intervals and hypothesis testing.
- Build an automated dashboard for real-time model monitoring.

---
