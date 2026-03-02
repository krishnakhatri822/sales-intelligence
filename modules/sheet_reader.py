"""
CSV-based Sales Data Reader Module
Fetches sales data from a public Google Sheets CSV export URL using pandas.
No Google Cloud or Google Sheets API required.
"""

import pandas as pd
from typing import Optional


def fetch_sales_data(csv_url: str, required_columns: Optional[list] = None) -> list:
    """
    Fetches sales data from a public CSV URL (e.g., Google Sheets CSV export).
    
    Args:
        csv_url: Public URL to the CSV file. For Google Sheets, use the published CSV export link.
        required_columns: Optional list of column names that must exist. If any are missing, raises ValueError.
        
    Returns:
        List of dictionaries, where each dict represents one row (keys = column headers).
        
    Raises:
        ValueError: If the URL is empty, required columns are missing, or the sheet has no data.
        ConnectionError: If the URL is unreachable or returns an error.
        
    Example:
        >>> data = fetch_sales_data("https://docs.google.com/spreadsheets/d/xxx/export?format=csv")
        >>> data[0]
        {'Date': '2025-02-24', 'Product': 'Widget A', 'Revenue': '1500', ...}
    """
    if not csv_url or not str(csv_url).strip():
        raise ValueError("CSV URL is empty or invalid.")
    
    try:
        df = pd.read_csv(csv_url)
    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty. Check that your sheet has data.")
    except (OSError, ConnectionError) as e:
        raise ConnectionError(
            f"Failed to fetch CSV from URL. Ensure the link is public and accessible. Original error: {e}"
        ) from e
    except Exception as e:
        error_msg = str(e).lower()
        if "url" in error_msg or "404" in error_msg or "403" in error_msg or "connection" in error_msg:
            raise ConnectionError(
                f"Failed to fetch CSV from URL. Ensure the link is public. Original error: {e}"
            ) from e
        raise ValueError(f"Failed to parse CSV: {e}") from e
    
    if df.empty:
        raise ValueError("The CSV file contains no rows. Check that your sheet has data beyond headers.")
    
    if required_columns:
        missing = [col for col in required_columns if col not in df.columns]
        if missing:
            raise ValueError(
                f"Required columns are missing: {missing}. "
                f"Available columns: {list(df.columns)}"
            )
    
    # Convert to list of dicts (NaN -> empty string for cleaner output)
    rows = df.fillna("").to_dict(orient="records")
    
    return rows


def format_sales_data_for_analysis(rows: list[dict]) -> str:
    """
    Converts a list of row dictionaries into a text format suitable for AI analysis.
    
    Args:
        rows: List of dictionaries from fetch_sales_data()
        
    Returns:
        Formatted string that the AI can understand
    """
    if not rows:
        return "No data found."
    
    lines = []
    # Header row
    headers = list(rows[0].keys())
    lines.append("\t".join(str(h) for h in headers))
    
    for row in rows:
        values = [str(row.get(h, "")) for h in headers]
        lines.append("\t".join(values))
    
    return "\n".join(lines)
