import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

# Load intents
with open("intents.json", "r") as f:
    data = json.load(f)

# Build dataset
X, y = [], []
for intent in data["intents"]:
    tag = intent["tag"]
    for pattern in intent["patterns"]:
        X.append(pattern.lower())
        y.append(tag)

# If no training examples for an intent (like unknown), we can add small synthetic examples
if "unknown" in [i["tag"] for i in data["intents"]] and sum(1 for label in y if label=="unknown")==0:
    X += ["????", "i don't know", "random text"]
    y += ["unknown"]*3

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Pipeline: TF-IDF + Logistic Regression
vectorizer = TfidfVectorizer(ngram_range=(1,2), min_df=1)
clf = LogisticRegression(max_iter=500)

pipeline = make_pipeline(vectorizer, clf)
pipeline.fit(X_train, y_train)

# Evaluate
y_pred = pipeline.predict(X_test)
print("=== Classification report ===")
print(classification_report(y_test, y_pred))

# Save model and vectorizer (we save the pipeline directly)
joblib.dump(pipeline, "intent_model.joblib")
print("Saved intent_model.joblib")
