"""
Configuration settings for the Sales Intelligence Automation System.
Loads from environment variables for security.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Sales data - public CSV export URL from Google Sheets
CSV_SALES_URL = os.getenv("CSV_SALES_URL", "")

# Google API credentials path (for Gmail only - JSON from Google Cloud Console)
GOOGLE_CREDENTIALS_PATH = os.getenv("GOOGLE_CREDENTIALS_PATH", "credentials.json")

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Email recipient
REPORT_EMAIL_TO = os.getenv("REPORT_EMAIL_TO", "")

# Schedule (Friday at 4 PM)
SCHEDULE_DAY = os.getenv("SCHEDULE_DAY", "friday")
SCHEDULE_TIME = os.getenv("SCHEDULE_TIME", "16:00")

# Paths (use env for cloud deployment; defaults work locally)
LOG_DIR = os.getenv("LOG_DIR", "logs")
DATA_DIR = os.getenv("DATA_DIR", "data")
