import streamlit as st
import os
from src.input.pdf_loader import load_pdf

# Page config
st.set_page_config(page_title="Mental Health Report Generator", layout="centered")

st.title("🧠 Mental Health Report Generator")
st.write("Upload counselling notes (PDF) to generate a personalized report.")

# Upload section
uploaded_file = st.file_uploader(
    "Upload Counselling Notes (PDF only)",
    type=["pdf"]
)

if uploaded_file:
    # Create temp folder if not exists
    os.makedirs("temp", exist_ok=True)

    temp_pdf_path = os.path.join("temp", uploaded_file.name)

    # Save uploaded file
    with open(temp_pdf_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("✅ PDF uploaded successfully")

    try:
        # STEP 1: Load & validate PDF
        validated_pdf = load_pdf(temp_pdf_path)
        st.info("📄 PDF validated and ready for text extraction")

        st.write("Next step: PDF → Text Extraction (NLP pipeline begins)")

    except Exception as e:
        st.error(str(e))
