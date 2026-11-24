
from pathlib import Path
import numpy as np
import pandas as pd

DATA_DIR = Path("data/processed")

def test_dataset_metadata():
    df = pd.read_csv(DATA_DIR / "metadata.csv")
    assert len(df) == 30
    assert df["label"].nunique() == 6

def test_dataset_splits():
    train = pd.read_csv(DATA_DIR / "train.csv")
    validation = pd.read_csv(DATA_DIR / "validation.csv")
    test = pd.read_csv(DATA_DIR / "test.csv")

    assert len(train) == 18
    assert len(validation) == 6
    assert len(test) == 6

def test_preprocessed_images():
    X = np.load(DATA_DIR / "X_train.npy")
    y = np.load(DATA_DIR / "y_train.npy")

    assert X.shape == (18, 224, 224, 3)
    assert X.dtype == np.float32
    assert y.shape == (18,)
    assert np.min(X) >= 0
    assert np.max(X) <= 1
