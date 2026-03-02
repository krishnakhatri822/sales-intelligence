"""
SMTP Email Sender Module
Sends emails via SMTP using Gmail or Outlook with app passwords.
"""

import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

from dotenv import load_dotenv

load_dotenv()

# SMTP configs for common providers
SMTP_CONFIG = {
    "gmail": {"server": "smtp.gmail.com", "port": 587},
    "outlook": {"server": "smtp-mail.outlook.com", "port": 587},
    "office365": {"server": "smtp.office365.com", "port": 587},
}


def _get_smtp_config(email_address: str) -> tuple:
    """Detect provider and return (server, port)."""
    domain = (email_address or "").lower().split("@")[-1]
    if "gmail.com" in domain or "googlemail.com" in domain:
        c = SMTP_CONFIG["gmail"]
        return c["server"], c["port"]
    if any(d in domain for d in ("outlook.com", "hotmail.com", "live.com", "msn.com")):
        return SMTP_CONFIG["outlook"]["server"], SMTP_CONFIG["outlook"]["port"]
    if "office365.com" in domain or "outlook.com" in domain:
        return SMTP_CONFIG["office365"]["server"], SMTP_CONFIG["office365"]["port"]
    # Default to Gmail; override via env if needed
    provider = os.getenv("SMTP_PROVIDER", "gmail").lower()
    c = SMTP_CONFIG.get(provider, SMTP_CONFIG["gmail"])
    return c["server"], c["port"]


def _parse_cc(cc_raw: str) -> list:
    """Parse comma-separated CC list, return list of trimmed addresses."""
    if not cc_raw or not str(cc_raw).strip():
        return []
    return [a.strip() for a in cc_raw.split(",") if a.strip()]


def send_email_smtp(subject: str, body: str) -> None:
    """
    Sends an email via SMTP to the main director with CC to the team.

    Uses:
        - EMAIL_ADDRESS: sender address
        - EMAIL_APP_PASSWORD: app-specific password
        - REPORT_EMAIL_TO: main director (primary recipient)
        - EMAIL_CC: comma-separated CC list (optional)

    Automatically uses Gmail or Outlook SMTP based on sender domain.
    Override with SMTP_PROVIDER=gmail|outlook|office365 if needed.

    Args:
        subject: Email subject.
        body: Plain-text or HTML email body.

    Raises:
        ValueError: If required env vars are missing.
        OSError: On SMTP connection or send errors.
    """
    email_address = os.getenv("EMAIL_ADDRESS", "").strip()
    app_password = os.getenv("EMAIL_APP_PASSWORD", "").strip()
    to_address = os.getenv("REPORT_EMAIL_TO", "").strip()
    cc_raw = os.getenv("EMAIL_CC", "")

    if not email_address:
        raise ValueError(
            "EMAIL_ADDRESS is not set. Add it to your .env file."
        )
    if not app_password:
        raise ValueError(
            "EMAIL_APP_PASSWORD is not set. Add it to your .env file. "
            "See APP_PASSWORD_GUIDE.md for how to create a Gmail app password."
        )
    if not to_address:
        raise ValueError(
            "REPORT_EMAIL_TO is not set. Add the director email to .env."
        )

    cc_list = _parse_cc(cc_raw)
    server, port = _get_smtp_config(email_address)

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = formataddr(("Sales Intelligence", email_address))
    msg["To"] = to_address
    if cc_list:
        msg["Cc"] = ", ".join(cc_list)

    text_part = MIMEText(body, "plain" if "<html" not in body.lower() else "html", "utf-8")
    msg.attach(text_part)

    recipients = [to_address] + cc_list

    try:
        with smtplib.SMTP(server, port, timeout=30) as smtp:
            smtp.ehlo()
            smtp.starttls()
            smtp.ehlo()
            smtp.login(email_address, app_password)
            smtp.sendmail(email_address, recipients, msg.as_string())
    except smtplib.SMTPAuthenticationError as e:
        raise OSError(
            "SMTP authentication failed. Check EMAIL_ADDRESS and EMAIL_APP_PASSWORD. "
            "For Gmail, use an app password, not your normal password. "
            f"Original error: {e}"
        ) from e
    except smtplib.SMTPRecipientsRefused as e:
        raise OSError(f"One or more recipients were refused: {e}") from e
    except smtplib.SMTPException as e:
        raise OSError(f"SMTP error while sending email: {e}") from e
    except OSError as e:
        raise OSError(
            f"Could not connect to {server}:{port}. Check your network and firewall. "
            f"Original error: {e}"
        ) from e
