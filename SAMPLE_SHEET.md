# Sample Google Sheet Structure

Your Google Sheet should have sales data that the AI can analyze. Here are example column layouts.

## Example 1: Simple Sales Data

| Date       | Product   | Revenue | Units | Region |
|------------|-----------|---------|-------|--------|
| 2025-02-24 | Widget A  | 1500    | 15    | North  |
| 2025-02-24 | Widget B  | 2200    | 22    | South  |
| 2025-02-25 | Widget A  | 800     | 8     | East   |

## Example 2: Pipeline / Deals

| Deal Name   | Value | Stage    | Close Date | Owner   |
|-------------|-------|----------|------------|---------|
| Acme Corp   | 50000 | Proposal | 2025-03-15 | John    |
| Tech Inc    | 25000 | Negotiation | 2025-03-01 | Sarah   |

## Example 3: Weekly Summary

| Metric      | This Week | Last Week | Change |
|-------------|-----------|-----------|--------|
| Revenue     | 45000     | 42000     | +7%    |
| New Leads   | 120       | 95        | +26%   |

The AI will adapt its analysis to whatever columns and structure you provide. Use `SHEET_RANGE` in `.env` to define which range to read (e.g. `Sales!A1:F500`).
