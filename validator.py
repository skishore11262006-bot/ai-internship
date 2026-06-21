def check_missing_fields(data):

    missing = []

    required_fields = [
        "Name",
        "Reg No",
        "College Name",
        "Aadhaar Number",
        "Phone",
        "Gmail ID",
        "Domain"
    ]

    for field in required_fields:

        if field not in data or data[field] == "":
            missing.append(field)

    return missing


def compare_data(student_data, offer_data):

    mismatches = []

    fields_to_compare = [
        "Name",
        "Reg No",
        "College Name"
    ]

    for field in fields_to_compare:

        if student_data.get(field, "").strip().lower() != \
           offer_data.get(field, "").strip().lower():

            mismatches.append(field)

    return mismatches