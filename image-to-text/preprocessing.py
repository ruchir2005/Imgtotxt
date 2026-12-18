"""Small, conservative OpenCV preprocessing helpers."""

import cv2
import numpy as np


def decode_image(image_bytes: bytes) -> np.ndarray:
    """Decode uploaded bytes and reject empty, corrupt, or unsupported images."""
    if not image_bytes:
        raise ValueError("The uploaded file is empty. Please choose a valid image.")
    encoded = np.frombuffer(image_bytes, dtype=np.uint8)
    image = cv2.imdecode(encoded, cv2.IMREAD_COLOR)
    if image is None or image.size == 0:
        raise ValueError("This file could not be read as an image. Please upload a JPG or PNG.")
    height, width = image.shape[:2]
    if height < 2 or width < 2:
        raise ValueError("The image is too small to process.")
    return image


def prepare_for_ocr(image: np.ndarray, *, resize: bool = False) -> np.ndarray:
    """Convert to grayscale and lightly denoise; optionally enlarge small images."""
    if image is None or image.size == 0:
        raise ValueError("No valid image was provided for preprocessing.")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # A small median filter reduces speckle while preserving printed edges.
    gray = cv2.medianBlur(gray, 3)
    if resize:
        height, width = gray.shape[:2]
        if max(height, width) < 1600:
            scale = min(2.0, 1600 / max(height, width))
            gray = cv2.resize(gray, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    return gray
