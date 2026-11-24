
from pathlib import Path
import json
import numpy as np
import pandas as pd
from image_pipeline import load_and_preprocess

DATA_DIR = Path("data/processed")
IMAGE_SIZE = (224, 224)

def preprocess_split(split_name, class_mapping):
    csv_path = DATA_DIR / f"{split_name}.csv"
    df = pd.read_csv(csv_path)

    images = []
    labels = []

    for _, row in df.iterrows():
        image = load_and_preprocess(
            row["image_path"],
            target_size=IMAGE_SIZE
        )

        images.append(image)
        labels.append(class_mapping[row["label"]])

    X = np.stack(images).astype(np.float32)
    y = np.array(labels, dtype=np.int64)

    np.save(DATA_DIR / f"X_{split_name}.npy", X)
    np.save(DATA_DIR / f"y_{split_name}.npy", y)

    print(f"{split_name}: {X.shape}, labels: {y.shape}")

def main():
    metadata = pd.read_csv(DATA_DIR / "metadata.csv")

    classes = sorted(metadata["label"].unique())
    class_mapping = {
        label: index
        for index, label in enumerate(classes)
    }

    with open(DATA_DIR / "class_mapping.json", "w") as file:
        json.dump(class_mapping, file, indent=4)

    for split in ["train", "validation", "test"]:
        preprocess_split(split, class_mapping)

    print("Preprocessing completed successfully.")

if __name__ == "__main__":
    main()
