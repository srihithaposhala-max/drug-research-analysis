
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

DATA_DIR = Path("data/processed")
MODEL_DIR = Path("reports/models")

def load_features(csv_file):
    df = pd.read_csv(DATA_DIR / csv_file)

    images = []

    for image_path in df["image_path"]:
        from PIL import Image

        image = Image.open(image_path).convert("RGB")
        image = image.resize((32, 32))

        images.append(np.asarray(image).flatten())

    return np.asarray(images, dtype=np.float32), df["label"].values

def main():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    X_train, y_train = load_features("train.csv")

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", SVC(
            kernel="linear",
            class_weight="balanced"
        ))
    ])

    model.fit(X_train, y_train)

    joblib.dump(model, MODEL_DIR / "baseline_svm.joblib")

    print("Model training completed.")
    print("Training samples:", len(X_train))
    print("Model saved successfully.")

if __name__ == "__main__":
    main()
