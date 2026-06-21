import fitz
import pytesseract
from PIL import Image
from pdf2image import convert_from_path

def read_pdf(pdf_path):

    text = ""

    pdf = fitz.open(pdf_path)

    for page in pdf:
        text += page.get_text()

    return text


def read_image(image_path):

    img = Image.open(image_path)

    text = pytesseract.image_to_string(img)

    return text

def read_document(file_path):

    if file_path.lower().endswith(".pdf"):
        return read_pdf(file_path)

    elif file_path.lower().endswith(
        (".jpg", ".jpeg", ".png")
    ):
        return read_image(file_path)

    return ""