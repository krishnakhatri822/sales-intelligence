"""
Shared Google Authentication Module
Handles OAuth for both Sheets and Gmail APIs with a single login.
"""

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import os.path

# Combined scopes for Sheets (read) and Gmail (send)
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.compose",
]

TOKEN_PATH = "token.json"


def get_credentials(credentials_path: str = "credentials.json") -> Credentials:
    """
    Gets valid Google credentials. Prompts for login if needed.
    
    Args:
        credentials_path: Path to your Google Cloud credentials JSON file
        
    Returns:
        Credentials object valid for both Sheets and Gmail
    """
    creds = None
    
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)
        
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())
    
    return creds
