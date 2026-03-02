"""
OpenAI-powered AI Analyzer Module
Analyzes sales data and generates insights, alerts, and recommendations.
"""

import os
from typing import Optional
from dotenv import load_dotenv
from openai import OpenAI

from modules.sheet_reader import format_sales_data_for_analysis

load_dotenv()


EXECUTIVE_SYSTEM_PROMPT = """You are a senior executive sales strategist reporting directly to C-suite leadership. Your analysis is relied upon for high-stakes decisions.

Write a clear, authoritative sales intelligence report. Be data-driven, concise, and actionable. Use precise numbers and trends from the data. Flag risks without alarmism. Recommend specific next steps with clear ownership.

Structure your response as a clean text report with these four sections, using the exact headings below:

## Executive Summary
[2–3 paragraphs: overall sales health, key metrics, critical trends, and bottom-line implications. Lead with the most important takeaway.]

## Risk Alerts
[Bullet list of urgent risks or concerns requiring immediate attention. Include specific data points that justify each alert. If none, state "No critical risks identified."]

## Strategic Insights
[Bullet list of important patterns, opportunities, or observations that inform strategy. Focus on what leadership should know for planning.]

## Recommended Actions
[Numbered list of concrete, actionable next steps. Each item should be specific enough to assign and track. Prioritize by impact.]

If the data is sparse or ambiguous, acknowledge limitations but provide your best professional assessment."""

WOW_CONTEXT_PROMPT = """

When LAST WEEK'S ANALYSIS is provided below, you MUST incorporate comparative context:
- **Week-over-week changes**: Call out what improved or declined vs. last week (metrics, risks, opportunities).
- **Growth or decline signals**: Identify emerging trends—new risks, recovering segments, accelerating or decelerating performance.
- **Momentum trends**: Note whether the business is accelerating, decelerating, or stabilizing compared to last week.
Weave these comparisons into the Executive Summary and Strategic Insights. If no prior analysis is provided, analyze this week's data standalone."""


def generate_sales_analysis(data: list, previous_summary: Optional[str] = None) -> str:
    """
    Generates an executive-level sales analysis from structured sales data.

    Args:
        data: Structured sales data from fetch_sales_data() (list of dicts).
        previous_summary: Last week's analysis text for week-over-week comparison (optional).

    Returns:
        Clean text analysis with Executive Summary, Risk Alerts, Strategic Insights,
        Recommended Actions, and (when previous_summary is provided) WoW changes,
        growth/decline signals, and momentum trends.

    Raises:
        ValueError: If OPENAI_API_KEY is not set in environment.
    """
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is not set. Add it to your .env file or environment."
        )

    sales_text = format_sales_data_for_analysis(data) if data else "No data provided."

    system_prompt = EXECUTIVE_SYSTEM_PROMPT
    if previous_summary and previous_summary.strip():
        system_prompt = EXECUTIVE_SYSTEM_PROMPT + WOW_CONTEXT_PROMPT

    user_content = f"Analyze this sales data and produce the executive report:\n\n{sales_text}"
    if previous_summary and previous_summary.strip():
        user_content += f"\n\n---\nLAST WEEK'S ANALYSIS (use for week-over-week comparison):\n{previous_summary.strip()}"

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content.strip()


def analyze_sales_data(sales_data: str, api_key: str) -> dict:
    """
    Sends sales data to OpenAI for analysis and returns structured insights.
    
    Args:
        sales_data: Formatted sales data (from sheet_reader.format_sheet_for_analysis)
        api_key: Your OpenAI API key
        
    Returns:
        Dictionary with: executive_summary, risk_alerts, strategic_insights, action_recommendations
    """
    client = OpenAI(api_key=api_key)
    
    system_prompt = """You are an expert sales analyst. Analyze the sales data provided and return a JSON object with exactly these keys:
- executive_summary: 2-3 paragraph summary for executives (key metrics, trends, overall health)
- risk_alerts: Array of strings - urgent risks or concerns that need attention
- strategic_insights: Array of strings - important patterns, opportunities, or observations
- action_recommendations: Array of strings - specific, actionable next steps

Be concise, data-driven, and professional. If data is sparse, note limitations but provide best-effort analysis.
Return ONLY valid JSON, no markdown or extra text."""

    user_prompt = f"""Analyze this sales data and provide the structured analysis:

{sales_data}

Return the JSON analysis."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3
    )
    
    content = response.choices[0].message.content.strip()
    
    # Remove markdown code blocks if present
    if content.startswith("```"):
        content = content.split("\n", 1)[1] if "\n" in content else content[3:]
    if content.endswith("```"):
        content = content.rsplit("```", 1)[0].strip()
    
    import json
    result = json.loads(content)
    
    return {
        "executive_summary": result.get("executive_summary", ""),
        "risk_alerts": result.get("risk_alerts", []),
        "strategic_insights": result.get("strategic_insights", []),
        "action_recommendations": result.get("action_recommendations", [])
    }
