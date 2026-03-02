"""
Scheduler - Runs the Sales Intelligence Report every Friday at 4 PM.
"""

import schedule
import time
from run_report import run_weekly_report
from modules.logger import get_logger

logger = get_logger("scheduler")


def _run_report_with_logging():
    """Wrapper to catch and log job failures so scheduler keeps running."""
    try:
        run_weekly_report()
    except Exception as e:
        logger.exception("Scheduled report failed: %s", e)


def run_scheduler():
    """
    Schedules run_weekly_report() every Friday at 16:00.
    Keeps the script running in an infinite loop.
    """
    schedule.every().friday.at("16:00").do(_run_report_with_logging)

    logger.info("Scheduler started. Report will run every Friday at 16:00.")
    logger.info("Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute


if __name__ == "__main__":
    run_scheduler()
