"""
Email Formatter Module
Formats the AI analysis into a professional HTML email report.
"""

from datetime import datetime


def format_email_report(analysis: dict, subject_prefix: str = "Weekly Sales Intelligence Report") -> tuple:
    """
    Formats the analysis into a professional HTML email.
    
    Args:
        analysis: Dictionary with executive_summary, risk_alerts, strategic_insights, action_recommendations
        subject_prefix: Prefix for the email subject
        
    Returns:
        Tuple of (subject, html_body)
    """
    today = datetime.now().strftime("%B %d, %Y")
    subject = f"{subject_prefix} - {today}"
    
    def section(title: str, items: list, bullet_char: str = "•") -> str:
        if not items:
            return f"<h3>{title}</h3><p><em>None identified</em></p>"
        lis = "".join(f"<li>{item}</li>" for item in items)
        return f"<h3>{title}</h3><ul>{lis}</ul>"
    
    risk_html = section("⚠️ Risk Alerts", analysis.get("risk_alerts", []))
    insights_html = section("💡 Strategic Insights", analysis.get("strategic_insights", []))
    actions_html = section("✅ Action Recommendations", analysis.get("action_recommendations", []))
    
    html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; max-width: 700px; margin: 0 auto; padding: 20px; }}
        h1 {{ color: #1a365d; border-bottom: 2px solid #3182ce; padding-bottom: 10px; }}
        h2 {{ color: #2d3748; margin-top: 28px; }}
        h3 {{ color: #4a5568; font-size: 1.1em; margin-top: 20px; }}
        p {{ margin: 12px 0; }}
        ul {{ margin: 8px 0; padding-left: 24px; }}
        li {{ margin: 6px 0; }}
        .footer {{ margin-top: 32px; padding-top: 16px; border-top: 1px solid #e2e8f0; font-size: 0.9em; color: #718096; }}
        .risk {{ color: #c53030; }}
    </style>
</head>
<body>
    <h1>Weekly Sales Intelligence Report</h1>
    <p class="footer"><strong>Generated:</strong> {today}</p>
    
    <h2>Executive Summary</h2>
    <p>{analysis.get("executive_summary", "No summary available.").replace(chr(10), "</p><p>")}</p>
    
    <h2>Risk Alerts</h2>
    {risk_html}
    
    <h2>Strategic Insights</h2>
    {insights_html}
    
    <h2>Action Recommendations</h2>
    {actions_html}
    
    <div class="footer">
        <p>This report was generated automatically by the Sales Intelligence Automation System.</p>
    </div>
</body>
</html>
"""
    
    return subject, html.strip()


def format_executive_email(analysis_text: str) -> tuple:
    """
    Formats AI analysis text into a professional executive email.

    Args:
        analysis_text: Full analysis text (e.g., from generate_sales_analysis()).

    Returns:
        Tuple of (subject, body) where:
          - subject looks like 'Weekly Sales Team Report – DD-MM-YYYY'
          - body is a structured, concise, professional email.
    """
    today_str = datetime.now().strftime("%d-%m-%Y")
    subject = f"Weekly Sales Team Report \u2013 {today_str}"

    body_lines = [
        "Dear Sales Leadership Team,",
        "",
        "Please find below the weekly sales analysis and key takeaways:",
        "",
        analysis_text.strip(),
        "",
        "If you would like a deeper drill-down on any of the items above,",
        "we can prepare a follow-up view by segment, region, or account.",
        "",
        "Best regards,",
        "Sales Intelligence Automation System",
    ]

    body = "\n".join(body_lines)
    return subject, body
