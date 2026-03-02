"""
Gmail Sender Module
Sends the formatted report via Gmail API.
"""

import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from googleapiclient.discovery import build

from modules.google_auth import get_credentials


def get_gmail_service(credentials_path: str = "credentials.json"):
    """
    Authenticates with Google and returns a Gmail API service object.
    
    Args:
        credentials_path: Path to your Google Cloud credentials JSON file
        
    Returns:
        Gmail API service object
    """
    creds = get_credentials(credentials_path)
    service = build("gmail", "v1", credentials=creds)
    return service


def send_email(to_address: str, subject: str, html_body: str, credentials_path: str = "credentials.json"):
    """
    Sends an HTML email via Gmail API.
    
    Args:
        to_address: Recipient email address
        subject: Email subject
        html_body: HTML content of the email
        credentials_path: Path to credentials JSON
        
    Returns:
        Sent message ID
    """
    service = get_gmail_service(credentials_path)
    
    message = MIMEMultipart("alternative")
    message["To"] = to_address
    message["Subject"] = subject
    
    html_part = MIMEText(html_body, "html")
    message.attach(html_part)
    
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    
    body = {"raw": raw}
    sent = service.users().messages().send(userId="me", body=body).execute()
    
    return sent.get("id")
