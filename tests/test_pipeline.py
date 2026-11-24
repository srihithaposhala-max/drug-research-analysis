
from pathlib import Path

import numpy as np
import pytest

from src.generate_synthetic_data import generate_images
from src.image_pipeline import load_and_preprocess


@pytest.fixture(scope="module", autouse=True)
def create_test_images():
    generate_images()


def test_synthetic_images_created():
    image_dir = Path("data/interim/synthetic")

    images = list(image_dir.glob("*/*.png"))

    assert len(images) == 9


def test_image_loading_and_preprocessing():
    image_path = Path(
        "data/interim/synthetic/sample_a/sample_a_0.png"
    )

    result = load_and_preprocess(image_path)

    assert isinstance(result, np.ndarray)
    assert result.shape == (224, 224, 3)
    assert result.dtype == np.float32
    assert np.min(result) >= 0
    assert np.max(result) <= 1


def test_invalid_image_path():
    with pytest.raises(ValueError):
        load_and_preprocess("invalid_image.png")
