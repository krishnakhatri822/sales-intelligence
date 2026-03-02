"""
Run Report - Main orchestrator for the Sales Intelligence Automation System.
Executes the full pipeline: CSV → AI Analysis → Email Report.
"""

import sys
from config import (
    CSV_SALES_URL,
    GOOGLE_CREDENTIALS_PATH,
    OPENAI_API_KEY,
    REPORT_EMAIL_TO,
)

from modules.analysis_history import load_last_analysis, save_last_analysis
from modules.logger import get_logger
from modules.sheet_reader import fetch_sales_data, format_sales_data_for_analysis
from modules.ai_analyzer import analyze_sales_data, generate_sales_analysis
from modules.email_formatter import format_email_report, format_executive_email
from modules.gmail_sender import send_email
from modules.smtp_sender import send_email_smtp

logger = get_logger()

# Minimum character length for a valid OpenAI analysis response
_MIN_ANALYSIS_LENGTH = 100


def _send_email_with_retry(subject: str, body: str, max_attempts: int = 2) -> None:
    """Send email, retrying once on failure."""
    last_error = None
    for attempt in range(1, max_attempts + 1):
        try:
            send_email_smtp(subject, body)
            return
        except Exception as e:
            last_error = e
            logger.warning("Email send attempt %d/%d failed: %s", attempt, max_attempts, e)
    logger.error("Email failed after %d attempts", max_attempts)
    raise last_error


def run_weekly_report() -> None:
    """
    Runs the full weekly report pipeline:
    1. fetch_sales_data() – load from CSV URL
    2. generate_sales_analysis() – AI analysis
    3. format_executive_email() – subject + body
    4. send_email_smtp() – send via SMTP

    Stops on empty data or invalid OpenAI response. Retries email once on failure.
    """
    try:
        logger.info("Report started")

        data = fetch_sales_data(CSV_SALES_URL)
        if not data or len(data) == 0:
            logger.warning("No rows fetched; stopping execution")
            return

        logger.info("Rows fetched: %d", len(data))

        previous_summary = load_last_analysis()
        if previous_summary:
            logger.info("Loaded last week's analysis for WoW comparison")
        analysis_text = generate_sales_analysis(data, previous_summary=previous_summary)
        if not analysis_text or not analysis_text.strip():
            logger.error("OpenAI response is empty; stopping execution")
            raise ValueError("OpenAI returned empty analysis")
        if len(analysis_text.strip()) < _MIN_ANALYSIS_LENGTH:
            logger.error(
                "OpenAI response too short (%d chars, min %d); stopping execution",
                len(analysis_text.strip()),
                _MIN_ANALYSIS_LENGTH,
            )
            raise ValueError("OpenAI response too short to be valid")

        logger.info("OpenAI analysis completed successfully")

        subject, body = format_executive_email(analysis_text)
        _send_email_with_retry(subject, body)
        logger.info("Email sent successfully")
        save_last_analysis(analysis_text)
        logger.info("Saved this week's analysis for next run")

    except Exception as e:
        logger.exception("Report failed: %s", e)
        raise


def run_full_report():
    """
    Runs the complete sales intelligence pipeline:
    1. Fetch data from Google Sheets
    2. Analyze with OpenAI
    3. Format report
    4. Send via Gmail
    """
    print("=" * 50)
    print("Sales Intelligence Report - Starting")
    print("=" * 50)

    # Validate config
    if not CSV_SALES_URL:
        print("ERROR: CSV_SALES_URL is not set in .env")
        sys.exit(1)
    if not OPENAI_API_KEY:
        print("ERROR: OPENAI_API_KEY is not set in .env")
        sys.exit(1)
    if not REPORT_EMAIL_TO:
        print("ERROR: REPORT_EMAIL_TO is not set in .env")
        sys.exit(1)

    # Step 1: Fetch sales data from CSV URL
    print("\n[1/4] Fetching sales data from CSV URL...")
    try:
        rows = fetch_sales_data(CSV_SALES_URL)
        sales_data = format_sales_data_for_analysis(rows)
        print(f"      Fetched {len(rows)} rows")
    except Exception as e:
        print(f"ERROR: Failed to read sheet: {e}")
        sys.exit(1)

    if not sales_data or sales_data.strip() == "No data found.":
        print("WARNING: No data found in sheet. Running analysis anyway (AI may note empty data).")

    # Step 2: Analyze with OpenAI
    print("\n[2/4] Analyzing data with OpenAI...")
    try:
        analysis = analyze_sales_data(sales_data, OPENAI_API_KEY)
        print("      Analysis complete")
    except Exception as e:
        print(f"ERROR: Failed to analyze: {e}")
        sys.exit(1)

    # Step 3: Format email
    print("\n[3/4] Formatting email report...")
    subject, html_body = format_email_report(analysis)

    # Step 4: Send email
    print("\n[4/4] Sending email...")
    try:
        msg_id = send_email(REPORT_EMAIL_TO, subject, html_body, GOOGLE_CREDENTIALS_PATH)
        print(f"      Email sent successfully (ID: {msg_id})")
    except Exception as e:
        print(f"ERROR: Failed to send email: {e}")
        sys.exit(1)

    print("\n" + "=" * 50)
    print("Report complete!")
    print("=" * 50)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].lower() == "weekly":
        run_weekly_report()
    else:
        run_full_report()
