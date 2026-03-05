import os
from PIL import Image

def get_image_resized(img_path):
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"Image not found: {img_path}")

    try:
        img = Image.open(img_path)
        img = img.resize(
            (800, int(800 * img.size[1] / img.size[0])), Image.Resampling.LANCZOS
        )
        return img
    except Exception as e:
        raise ValueError(f"Error processing image {img_path}: {e}")