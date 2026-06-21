import re

def extract_aadhaar(text):
    match = re.search(r"\b\d{4}\s?\d{4}\s?\d{4}\b", text)

    if match:
        return match.group().replace(" ", "")

    return ""