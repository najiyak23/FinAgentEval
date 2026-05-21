import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

df = pd.read_csv("results/llm_predictions.csv")

# remove failed rows
df = df[df["llm_prediction"] != "ERROR"]

y_true = df["label"]
y_pred = df["llm_prediction"]

accuracy = accuracy_score(y_true, y_pred)
report = classification_report(y_true, y_pred)
cm = confusion_matrix(y_true, y_pred)

# print
print("Accuracy:", accuracy)
print("\nClassification Report:\n")
print(report)
print("\nConfusion Matrix:\n")
print(cm)

# save to txt
with open("results/evaluation_report.txt", "w") as f:
    f.write(f"Accuracy: {accuracy}\n\n")
    f.write("Classification Report:\n")
    f.write(report)
    f.write("\nConfusion Matrix:\n")
    f.write(str(cm))

print("\nSaved: results/evaluation_report.txt")