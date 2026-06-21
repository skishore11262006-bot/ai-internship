import pandas as pd
import os
from openpyxl import load_workbook
from openpyxl.styles import PatternFill


def save_to_excel(student_data):

    file_name = "approved_students.xlsx"

    new_row = pd.DataFrame([student_data])

    if os.path.exists(file_name):

        existing_data = pd.read_excel(file_name)

        duplicate = (
            (existing_data["Name"] == student_data["Name"]) &
            (existing_data["Reg No"] == student_data["Reg No"]) &
            (existing_data["Gmail ID"] == student_data["Gmail ID"])
        )

        if duplicate.any():
            print("Duplicate record found. Not saved.")
            return

        updated_data = pd.concat(
            [existing_data, new_row],
            ignore_index=True
        )

        updated_data.to_excel(
            file_name,
            index=False
        )

    else:

        new_row.to_excel(
            file_name,
            index=False
        )

    # ===== COLOR FORMATTING =====

    wb