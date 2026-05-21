# FinAgentEval

AI evaluation framework for crypto trading decisions using LLMs.

## Objective
Evaluate whether an LLM can classify crypto news headlines into:
- BUY
- SELL
- HOLD

## Workflow
1. Collect crypto news data
2. Create labeled dataset
3. Query LLM via OpenRouter
4. Compare predictions against ground truth
5. Compute evaluation metrics

## Metrics
- Accuracy: 50%
- Precision
- Recall
- F1 Score
- Confusion Matrix

## Tech Stack
- Python
- Pandas
- Scikit-learn
- OpenRouter API
- NewsAPI