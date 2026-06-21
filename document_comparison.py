def compare_data(student_data, document_text):

    aadhaar_no = student_data.get("Aadhaar Number", "")

    if aadhaar_no and aadhaar_no in document_text:
        return True

    return False