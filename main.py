from gmail_reader import read_emails
from extractor import extract_data
from validator import check_missing_fields
from excel_manager import save_to_excel

from attachment_downloader import download_attachments
from document_reader import read_document
from document_comparison import compare_data
from aadhaar_extractor import extract_aadhaar

from email_sender import (
send_approval_email,
send_missing_data_email
)

def main():

    emails = read_emails()

    for email_text in emails:

        print("\nEMAIL FOUND")
        print("----------------")

        student_data = extract_data(email_text)

        print("\nEXTRACTED DATA:")
        print(student_data)

        # Download Attachments
        attachments = download_attachments(email_text)

    for file in attachments:

        document_text = read_document(file)

        print("\nDOCUMENT TEXT:")
        print(document_text)

        aadhaar_number = extract_aadhaar(document_text)

        student_data["Aadhaar Number"] = aadhaar_number

        def compare_data(student_data, 
                         document_text):

         aadhaar_no = student_data.get("Aadhaar" \
         " Number", "")

        if aadhaar_no and aadhaar_no in document_text:
              return True
              return False

        # Compare document data
        compare_result = compare_data(
            student_data,
            document_text
        )

        print("\nCOMPARE RESULT:")
        print(compare_result)

    # Missing Fields Check
    missing_fields = check_missing_fields(
        student_data
    )

    if len(missing_fields) == 0:

        save_to_excel(student_data)

        if student_data.get("Gmail ID"):

            send_approval_email(
                student_data["Gmail ID"]
            )

        print("APPROVED")

    else:

        if student_data.get("Gmail ID"):

            send_missing_data_email(
                student_data["Gmail ID"],
                missing_fields
            )

        print("MISSING INFORMATION")

if __name__ == "__main__":
    main()