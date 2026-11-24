
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd

from PIL import Image
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

DATA_DIR = Path("data/processed")
MODEL_PATH = Path("reports/models/baseline_svm.joblib")
OUTPUT_DIR = Path("reports/results")

def load_features():
    df = pd.read_csv(DATA_DIR / "test.csv")
    images = []

    for image_path in df["image_path"]:
        image = Image.open(image_path).convert("RGB")
        image = image.resize((32, 32))
        images.append(np.asarray(image).flatten())

    return np.asarray(images, dtype=np.float32), df["label"].values

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    model = joblib.load(MODEL_PATH)
    X_test, y_test = load_features()

    predictions = model.predict(X_test)

    results = {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "precision_macro": float(
            precision_score(
                y_test, predictions,
                average="macro", zero_division=0
            )
        ),
        "recall_macro": float(
            recall_score(
                y_test, predictions,
                average="macro", zero_division=0
            )
        ),
        "f1_macro": float(
            f1_score(
                y_test, predictions,
                average="macro", zero_division=0
            )
        )
    }

    with open(OUTPUT_DIR / "metrics.json", "w") as file:
        json.dump(results, file, indent=4)

    labels = sorted(set(y_test) | set(predictions))

    report = classification_report(
        y_test,
        predictions,
        labels=labels,
        zero_division=0
    )

    with open(OUTPUT_DIR / "classification_report.txt", "w") as file:
        file.write(report)

    matrix = confusion_matrix(
        y_test, predictions, labels=labels
    )

    pd.DataFrame(
        matrix,
        index=labels,
        columns=labels
    ).to_csv(OUTPUT_DIR / "confusion_matrix.csv")

    print("Evaluation completed.")
    print(json.dumps(results, indent=4))
    print(report)

if __name__ == "__main__":
    main()
