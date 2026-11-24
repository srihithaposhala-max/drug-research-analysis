
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

DATA_DIR = Path("data/interim/synthetic_dataset")
OUTPUT_DIR = Path("data/processed")

def prepare_dataset():
    records = []

    for category in ["packaging", "tablets_capsules"]:
        category_dir = DATA_DIR / category

        for label_dir in sorted(category_dir.iterdir()):
            if not label_dir.is_dir():
                continue

            for image_path in sorted(label_dir.glob("*.png")):
                records.append({
                    "image_path": str(image_path),
                    "category": category,
                    "label": label_dir.name
                })

    df = pd.DataFrame(records)

    if df.empty:
        raise ValueError("No dataset images found.")

    if df["label"].value_counts().min() < 3:
        raise ValueError("Each class needs at least 3 images.")

    train, temporary = train_test_split(
        df,
        test_size=0.40,
        random_state=42,
        stratify=df["label"]
    )

    validation, test = train_test_split(
        temporary,
        test_size=0.50,
        random_state=42,
        stratify=temporary["label"]
    )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_DIR / "metadata.csv", index=False)
    train.to_csv(OUTPUT_DIR / "train.csv", index=False)
    validation.to_csv(OUTPUT_DIR / "validation.csv", index=False)
    test.to_csv(OUTPUT_DIR / "test.csv", index=False)

    print("Dataset preparation completed.")
    print("Total images:", len(df))
    print("Training images:", len(train))
    print("Validation images:", len(validation))
    print("Testing images:", len(test))

if __name__ == "__main__":
    prepare_dataset()
