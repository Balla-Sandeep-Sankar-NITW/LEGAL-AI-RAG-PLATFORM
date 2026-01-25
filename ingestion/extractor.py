import pdfplumber
import pytesseract
from PIL import Image

def extract_text(file):
    """
    Extract text from PDF or image.
    """
    filename = file.name.lower()

    if filename.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()

    else:
        image = Image.open(file)
        return pytesseract.image_to_string(image)
