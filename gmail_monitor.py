import os.path
import pickle
import sys
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# Set console encoding to UTF-8
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Gmail read-only scope
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def connect_gmail():
    creds = None
    # token.pickle stores user session
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    # Agar creds nahi valid hai toh login karo
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save creds for next use
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    service = build('gmail', 'v1', credentials=creds)
    return service

def check_unread_emails(service):
    try:
        print("Checking unread emails...")
        results = service.users().messages().list(
            userId='me',
            labelIds=['INBOX'],
            q="is:unread",
            maxResults=500
        ).execute()
        messages = results.get('messages', [])
        email_texts = []
        if not messages:
            print("✓ No unread emails in inbox.")
        else:
            print(f"✓ {len(messages)} unread email(s) found.")
            # Sirf pehle 10 emails ke snippets dikhao
            for msg in messages[:10]:
                msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
                snippet = msg_data.get('snippet', '')
                email_texts.append(snippet)
                if snippet:
                    safe_snippet = snippet.encode('utf-8', errors='ignore').decode('utf-8', errors='ignore')
                    print(f"  - {safe_snippet[:80]}...")
            if len(messages) > 10:
                print(f"  ... and {len(messages) - 10} more emails")
        return email_texts
    except Exception as e:
        print(f"Error checking emails: {e}")
        return []

if __name__ == "__main__":
    service = connect_gmail()
    emails = check_unread_emails(service)
