def send_approval_email(email):

    print("\nEMAIL SENT")
    print("To:", email)
    print("Subject: Internship Application Approved")
    print(
        """
Dear Student,

Your internship application has been verified successfully.

Status: APPROVED

Thank you.

Regards,
AI Internship Team
        """
    )


def send_missing_data_email(email, missing_fields):

    print("\nEMAIL SENT")
    print("To:", email)
    print("Subject: Missing Information")

    print(
        f"""
Dear Student,

Your application is incomplete.

Missing Fields:

{', '.join(missing_fields)}

Please send the missing details.

Regards,
AI Internship Team
        """
    )


def send_mismatch_email(email, mismatches):

    print("\nEMAIL SENT")
    print("To:", email)
    print("Subject: Data Verification Failed")

    print(
        f"""
Dear Student,

Your submitted information does not match the offer letter.

Mismatch Fields:

{', '.join(mismatches)}

Please verify and resubmit.

Regards,
AI Internship Team
        """
    )