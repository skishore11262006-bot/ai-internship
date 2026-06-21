import re

def extract_data(text):
    data = {}

    # Name (optional - email signature or pattern)
    name_match = re.search(r"Name:\s*(.*)", text)
    data["Name"] = name_match.group(1) if name_match else ""

    # Reg No
    reg_match = re.search(r"Reg\s*No:\s*(\w+)", text)
    data["Reg No"] = reg_match.group(1) if reg_match else ""

    # Aadhaar
    aadhaar_match = re.search(r"\b\d{12}\b", text)
    data["Aadhaar Number"] = aadhaar_match.group(0) if aadhaar_match else ""

    # Phone
    phone_match = re.search(r"\b\d{10}\b", text)
    data["Phone"] = phone_match.group(0) if phone_match else ""

    # Gmail
    email_match = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    data["Gmail ID"] = email_match.group(0) if email_match else ""

    return data