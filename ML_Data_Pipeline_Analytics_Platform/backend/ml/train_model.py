from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score

DATA_PATH = Path("data/processed_events.csv")
MODEL_PATH = Path("backend/ml/conversion_model.pkl")

def train_model():
    if not DATA_PATH.exists():
        raise FileNotFoundError("Processed data not found. Run backend/pipeline/run_pipeline.py first.")

    df = pd.read_csv(DATA_PATH)

    features = ["session_duration", "pages_viewed", "cart_value", "previous_purchases"]
    target = "converted"

    X = df[features]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    metrics = {
        "accuracy": round(accuracy_score(y_test, predictions), 4),
        "precision": round(precision_score(y_test, predictions), 4),
        "recall": round(recall_score(y_test, predictions), 4)
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("Model trained successfully.")
    print(metrics)

if __name__ == "__main__":
    train_model()
