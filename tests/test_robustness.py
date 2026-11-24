
from pathlib import Path
import numpy as np
import pytest

from src.image_pipeline import load_and_preprocess

def test_missing_image():
    with pytest.raises(ValueError):
        load_and_preprocess("missing_image.png")

def test_image_output_shape():
    image_path = Path(
        "data/interim/synthetic_dataset/"
        "packaging/box/box_1.png"
    )

    image = load_and_preprocess(image_path)

    assert image.shape == (224, 224, 3)

def test_image_value_range():
    image_path = Path(
        "data/interim/synthetic_dataset/"
        "tablets_capsules/round_tablet/"
        "round_tablet_1.png"
    )

    image = load_and_preprocess(image_path)

    assert np.min(image) >= 0
    assert np.max(image) <= 1
