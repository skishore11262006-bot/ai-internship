import re

def extract_college_id_data(text):

    data = {
        "Reg No": "",
        "College Name": ""
    }

    # Register Number
    reg_match = re.search(r"\b\d{2}[A-Z]{2}\d{3}\b", text)

    if reg_match:
        data["Reg No"] = reg_match.group()

    # College Name
    college_patterns = [
        r"(.*?College.*?)\n",
        r"(.*?Institute.*?)\n",
        r"(.*?University.*?)\n"
    ]

    for pattern in college_patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            data["College Name"] = match.group(1).strip()
            break

    return data