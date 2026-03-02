"""
Analysis History Module
Stores and loads last week's analysis summary for week-over-week comparison.
"""

import json
import os
from datetime import datetime
from typing import Optional

_DATA_DIR = os.getenv("DATA_DIR", "data")
ANALYSIS_FILE = os.path.join(_DATA_DIR, "last_analysis.json")


def _ensure_data_dir() -> None:
    """Create data/ directory if it doesn't exist."""
    os.makedirs(os.path.dirname(ANALYSIS_FILE), exist_ok=True)


def save_last_analysis(summary: str) -> None:
    """
    Stores this week's analysis summary for next week's comparison.

    Args:
        summary: Full analysis text from generate_sales_analysis().
    """
    _ensure_data_dir()
    payload = {
        "summary": summary,
        "saved_at": datetime.utcnow().isoformat() + "Z",
    }
    with open(ANALYSIS_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


def load_last_analysis() -> Optional[str]:
    """
    Loads last week's analysis summary if it exists.

    Returns:
        Last week's summary text, or None if file doesn't exist or is invalid.
    """
    if not os.path.exists(ANALYSIS_FILE):
        return None
    try:
        with open(ANALYSIS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("summary") if isinstance(data, dict) else None
    except (json.JSONDecodeError, IOError):
        return None
