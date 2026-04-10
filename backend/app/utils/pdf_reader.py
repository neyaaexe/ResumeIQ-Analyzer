# backend/app/utils/pdf_reader.py

from fastapi import UploadFile
import pdfplumber
from pdf2image import convert_from_bytes
import pytesseract

# Set the path to your Tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Set Poppler bin path
POPPLER_PATH = r"C:\Users\NEYAA\Downloads\poppler-25.12.0\Library\bin"

def extract_text_from_pdf(file: UploadFile) -> str:
    """
    Extracts text from a PDF using pdfplumber first.
    If pdfplumber fails or extracts no text, it uses OCR (pdf2image + pytesseract).
    """
    text = ""

    # --- Try pdfplumber first ---
    try:
        file.file.seek(0)  # Reset file pointer
        with pdfplumber.open(file.file) as pdf:
            print("[DEBUG] Using pdfplumber...")
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
                else:
                    print(f"[DEBUG] Page {i+1} has no text.")
    except Exception as e:
        print(f"[DEBUG] pdfplumber error: {e}")

    # --- Fallback to OCR if no text extracted ---
    if not text.strip():
        try:
            print("[DEBUG] Using OCR fallback with pdf2image + pytesseract...")
            file.file.seek(0)
            pdf_bytes = file.file.read()
            images = convert_from_bytes(pdf_bytes, poppler_path=POPPLER_PATH)
            for i, img in enumerate(images):
                ocr_text = pytesseract.image_to_string(img)
                print(f"[DEBUG] OCR extracted {len(ocr_text)} characters from page {i+1}")
                text += ocr_text + "\n"
        except Exception as e:
            print(f"[DEBUG] OCR error: {e}")

    return text.strip()