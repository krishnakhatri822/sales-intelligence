"""
Entry point for Sales Intelligence Automation System.

Run the report manually:
    python app.py
    or
    python run_report.py

Run the scheduler (every Friday at 4 PM):
    python scheduler.py
"""

from run_report import run_full_report

if __name__ == "__main__":
    run_full_report()
