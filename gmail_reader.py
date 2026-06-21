from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

import base64
import fitz

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def read_emails():
    creds = None

    if os.path.exists("token.json"):
        from google.oauth2.credentials import Credentials
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)

    results = service.users().messages().list(
        userId="me",
        maxResults=10
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for msg in messages:
        txt = service.users().messages().get(
            userId="me",
            id=msg["id"]
        ).execute()

        try:
            data = txt["payload"]["parts"][0]["body"]["data"]
            text = base64.urlsafe_b64decode(data).decode("utf-8")

            print("\nEMAIL FOUND")
            print("----------------")
            print(text)
            print("----------------")
            print("\nPAYLOAD CHECK")
            print(txt["payload"])

            emails.append(text)
        except:
            pass
    return emails