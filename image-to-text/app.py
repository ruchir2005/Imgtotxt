"""Streamlit interface for the local EasyOCR image-to-text extractor."""

import streamlit as st

from ocr_engine import extract_text


st.set_page_config(page_title="Image to Text Extractor", page_icon="📝", layout="centered")
st.title("Image to Text Extractor")
st.write("Upload a printed-text image and extract its contents locally with EasyOCR.")

uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if "extracted_text" not in st.session_state:
    st.session_state.extracted_text = ""

if uploaded_file is not None:
    image_bytes = uploaded_file.getvalue()
    st.image(image_bytes, caption=uploaded_file.name, use_container_width=True)

    if st.button("Extract Text", type="primary"):
        with st.spinner("Reading text from the image… This may take a moment the first time."):
            try:
                st.session_state.extracted_text = extract_text(image_bytes)
                st.session_state.source_name = uploaded_file.name
            except (ValueError, RuntimeError) as exc:
                st.session_state.extracted_text = ""
                st.error(str(exc))
            except Exception as exc:  # Keep unexpected OCR/library errors friendly in the UI.
                st.session_state.extracted_text = ""
                st.error(f"Text extraction failed. Please try another image. Details: {exc}")

if st.session_state.extracted_text:
    st.subheader("Extracted text")
    st.text_area("Edit the extracted text before downloading", key="extracted_text", height=260)
    st.download_button(
        "Download Text",
        data=st.session_state.extracted_text.encode("utf-8"),
        file_name="output.txt",
        mime="text/plain; charset=utf-8",
    )
elif uploaded_file is not None and st.session_state.get("source_name") == uploaded_file.name:
    st.info("No text was detected. Try a sharper image with clear, well-lit text.")
