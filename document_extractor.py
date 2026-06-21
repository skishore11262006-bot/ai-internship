document_extractor.py

import pdfplumber
import re

def extract_text_from_pdf(pdf_file):

 full_text = ""

with pdfplumber.open(pdf_file) as pdf:

    for page in pdf.pages:

        text = page.extract_text()

        if text:
            full_text += text + "\n"
return full_text

def extract_document_data(text):

 data = {}

# Aadhaar Number
aadhaar_match = re.search(
    r"\b\d{4}\s?\d{4}\s?\d{4}\b",
    text
)

if aadhaar_match:
    data["Aadhaar Number"] = aadhaar_match.group()

# Gmail
email_match = re.search(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    text
)

if email_match:
    data["Gmail ID"] = email_match.group()

# Phone
phone_match = re.search(
    r"\b[6-9]\d{9}\b",
    text
)

if phone_match:
    data["Phone"] = phone_match.group()

return data

import pdfplumber
import re

def extract_text_from_pdf(pdf_file):

 full_text = ""

with pdfplumber.open(pdf_file) as pdf:

    for page in pdf.pages:

        text = page.extract_text()

        if text:
            full_text += text + "\n"

return full_text

def extract_document_data(text):

 data = {}

aadhaar_match = re.search(
    r"\b\d{4}\s?\d{4}\s?\d{4}\b",
    text
)

if aadhaar_match:
    data["Aadhaar Number"] = aadhaar_match.group()

phone_match = re.search(
    r"\b[6-9]\d{9}\b",
    text
)

if phone_match:
    data["Phone"] = phone_match.group()

email_match = re.search(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    text
)

if email_match:
    data["Gmail ID"] = email_match.group()

return data