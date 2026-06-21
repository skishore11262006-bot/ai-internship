import re

def parse_email(email_text):

    data = {
        "Name": "",
        "Reg No": "",
        "College Name": "",
        "Aadhaar Number": "",
        "Phone": "",
        "Gmail ID": "",
        "Domain": ""
    }

    patterns = {
        "Name": r"Name:\s*(.*)",
        "Reg No": r"Reg No:\s*(.*)",
        "College Name": r"College Name:\s*(.*)",
        "Aadhaar Number": r"Aadhaar Number:\s*(.*)",
        "Phone": r"Phone:\s*(.*)",
        "Gmail ID": r"Gmail ID:\s*(.*)",
        "Domain": r"Domain:\s*(.*)"
    }

    for key, pattern in patterns.items():

        match = re.search(pattern, email_text)

        if match:
            data[key] = match.group(1).strip()

    return data