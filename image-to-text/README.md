# Image to Text Extractor

A small local Streamlit application that reads printed English text from JPG, JPEG, and PNG images with EasyOCR. Images are processed on your computer; the app does not use a cloud OCR service.

## Requirements

- Python 3.10 or newer
- `uv`

## Run on macOS

Open Terminal and run these commands:

```sh
cd image-to-text
uv init --bare
uv add streamlit easyocr opencv-python-headless numpy
uv run streamlit run app.py
```

`uv init --bare` creates the project metadata without replacing the supplied application files. `uv add` records and installs the dependencies in `pyproject.toml` and `uv.lock`. The first run may take longer because EasyOCR downloads its English recognition and detection model files. PyTorch, used internally by EasyOCR, is installed as a dependency.

If you already have `uv`, no separate virtual environment setup is needed. Stop the app with `Ctrl+C` in Terminal.

## How it works

1. Streamlit accepts an image upload and previews it.
2. OpenCV decodes and validates the image bytes, converts the image to grayscale, and applies a light median filter to reduce speckle. The preprocessing function also supports optional upscaling for small images.
3. A cached EasyOCR reader configured for English detects text regions and recognizes their contents. The reader is initialized once and reused, and EasyOCR's detection order is retained.
4. The result appears in an editable text area and can be downloaded as UTF-8 `output.txt`.

EasyOCR uses a text detector to locate text areas and a recognition model to turn those areas into characters. Its local neural models run through PyTorch. The app does not show confidence scores in the main text, keeping the output ready to edit and save.

## Project files

```text
image-to-text/
├── app.py
├── ocr_engine.py
├── preprocessing.py
├── requirements.txt
├── README.md
└── sample_images/
```

`sample_images/` is available for optional example images; no sample image is needed to run the app.
