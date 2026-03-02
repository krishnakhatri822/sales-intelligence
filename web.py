"""
Web trigger for Render free tier.
Run report when /run is called with correct API key.
External cron (e.g. cron-job.org) pings this on Friday 4 PM.
"""

import os
from flask import Flask, jsonify, request

app = Flask(__name__)

CRON_SECRET = os.getenv("CRON_SECRET", "")


def _trigger_report():
    """Run the weekly report (imported here to avoid circular deps)."""
    from run_report import run_weekly_report
    run_weekly_report()


@app.route("/")
def health():
    """Health check for Render."""
    return jsonify({"status": "ok", "service": "sales-intelligence"})


@app.route("/run", methods=["GET", "POST"])
def run():
    """
    Trigger the weekly report. Requires X-API-Key header matching CRON_SECRET.
    """
    if not CRON_SECRET:
        return jsonify({"error": "CRON_SECRET not configured"}), 500
    key = request.headers.get("X-API-Key", "") or request.args.get("key", "")
    if key != CRON_SECRET:
        return jsonify({"error": "unauthorized"}), 401
    try:
        _trigger_report()
        return jsonify({"status": "ok", "message": "Report sent"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
