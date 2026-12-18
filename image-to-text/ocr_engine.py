"""EasyOCR setup and text recognition helpers."""

import easyocr
import streamlit as st

from preprocessing import decode_image, prepare_for_ocr


@st.cache_resource(show_spinner=False)
def get_reader() -> easyocr.Reader:
    """Create one English OCR reader and reuse it for the Streamlit session."""
    return easyocr.Reader(["en"], gpu=False)


def extract_text(image_bytes: bytes, *, resize: bool = False) -> str:
    """Validate, preprocess, and recognize text from an uploaded image."""
    image = decode_image(image_bytes)
    processed = prepare_for_ocr(image, resize=resize)
    try:
        detections = get_reader().readtext(processed, detail=1, paragraph=False)
    except Exception as exc:
        raise RuntimeError(f"EasyOCR could not process this image: {exc}") from exc

    # EasyOCR returns detections in reading order; retain that order and omit
    # confidence scores here so the editable result remains plain text.
    return "\n".join(text.strip() for _box, text, _confidence in detections if text.strip())
