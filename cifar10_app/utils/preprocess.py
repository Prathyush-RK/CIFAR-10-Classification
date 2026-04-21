import numpy as np
from PIL import Image


def preprocess_image(pil_image):
    """Convert a PIL image to the format expected by the CIFAR-10 model.

    Steps:
        1. Force RGB (handles grayscale PNGs)
        2. Resize to 32x32 (CIFAR-10 input size)
        3. Normalize pixel values to [0, 1]
        4. Add batch dimension -> shape (1, 32, 32, 3)

    Args:
        pil_image: A PIL.Image object of any size/mode.

    Returns:
        numpy array of shape (1, 32, 32, 3), dtype float32, values in [0, 1].
    """
    img = pil_image.convert("RGB")                    # ensure 3 channels
    img = img.resize((32, 32))                        # CIFAR-10 input size
    arr = np.array(img).astype('float32') / 255.0
    return np.expand_dims(arr, axis=0)                # shape: (1, 32, 32, 3)
