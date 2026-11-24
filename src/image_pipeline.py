
import cv2
import numpy as np

def load_and_preprocess(image_path, target_size=(224, 224)):
    """
    Load an image, convert it to RGB,
    resize it and normalize pixel values.
    """

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError(f"Unable to load image: {image_path}")

    # OpenCV loads images in BGR format
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Resize image
    image = cv2.resize(image, target_size)

    # Normalize pixels to range 0 to 1
    image = image.astype(np.float32) / 255.0

    return image
