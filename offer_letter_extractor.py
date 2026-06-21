def extract_offer_data(text):

    data = {
        "Name": "",
        "Domain": ""
    }

    lines = text.split("\n")

    for line in lines:

        if "Name" in line:
            data["Name"] = line.split(":")[-1].strip()

        if "Domain" in line:
            data["Domain"] = line.split(":")[-1].strip()

    return data