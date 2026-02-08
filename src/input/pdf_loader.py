import os
from PyPDF2 import PdfReader   # or pdfplumber, fitz, etc.

def load_pdf(pdf_path: str):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError("PDF file not found")

    if not pdf_path.lower().endswith(".pdf"):
        raise ValueError("Uploaded file is not a PDF")

    reader = PdfReader(pdf_path)

    if len(reader.pages) == 0:
        raise ValueError("PDF has no pages")

    return pdf_path   # for now (later return extracted text)
