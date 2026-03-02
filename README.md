# Sales Intelligence Automation System

An AI-powered Python system that automatically generates weekly sales intelligence reports from Google Sheets, analyzes them with OpenAI, and emails the results every Friday at 4 PM.

---

## What This System Does

1. **Reads** sales data from Google Sheets
2. **Analyzes** it using OpenAI
3. **Generates**:
   - Executive summary
   - Risk alerts
   - Strategic insights
   - Action recommendations
4. **Formats** a professional HTML email report
5. **Sends** the email via Gmail
6. **Runs automatically** every Friday at 4 PM

---

## Project Structure

```
sales-intelligence-ai/
├── config.py              # Loads settings from .env
├── run_report.py          # Main pipeline (run manually)
├── scheduler.py           # Runs report every Friday at 4 PM
├── requirements.txt       # Python dependencies
├── .env.example           # Template for your secrets
├── .gitignore
├── credentials.json       # (You add) Google Cloud credentials
├── .env                   # (You add) Your API keys and settings
├── token.json             # (Auto-generated) Google OAuth token
└── modules/
    ├── __init__.py
    ├── google_auth.py     # Shared Google authentication
    ├── sheet_reader.py    # Reads from Google Sheets
    ├── ai_analyzer.py     # OpenAI analysis
    ├── email_formatter.py # Formats the report
    └── gmail_sender.py    # Sends via Gmail
```

---

## Step-by-Step Setup Guide

### Step 1: Install Python

1. Download Python 3.10+ from [python.org](https://www.python.org/downloads/)
2. During install, **check "Add Python to PATH"**
3. Verify in terminal:
   ```bash
   python --version
   ```

---

### Step 2: Create Virtual Environment (Recommended)

This keeps the project dependencies isolated:

```bash
cd sales-intelligence-ai
python -m venv venv
```

**Activate it:**
- Windows (PowerShell): `.\venv\Scripts\Activate.ps1`
- Windows (CMD): `.\venv\Scripts\activate.bat`
- Mac/Linux: `source venv/bin/activate`

You should see `(venv)` at the start of your prompt.

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4: Set Up Google Cloud Project (Sheets + Gmail)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or select one)
3. Enable APIs:
   - Go to **APIs & Services** → **Library**
   - Search for **Google Sheets API** → Enable
   - Search for **Gmail API** → Enable
4. Create OAuth credentials:
   - Go to **APIs & Services** → **Credentials**
   - Click **Create Credentials** → **OAuth client ID**
   - Choose **Desktop app**
   - Download the JSON file
   - Rename it to `credentials.json` and put it in the project folder
5. Configure OAuth consent screen:
   - Go to **OAuth consent screen**
   - Choose **External** (or Internal for Google Workspace)
   - Add your email as a test user if using External

---

### Step 5: Set Up Google Sheet

1. Create a Google Sheet with your sales data (or use an existing one)
2. **Share** the sheet with the same Gmail account you’ll use for OAuth
3. Copy the **Sheet ID** from the URL:
   ```
   https://docs.google.com/spreadsheets/d/THIS_IS_YOUR_SHEET_ID/edit
   ```

---

### Step 6: Get OpenAI API Key

1. Sign up at [platform.openai.com](https://platform.openai.com/)
2. Go to **API keys** → **Create new secret key**
3. Copy the key (starts with `sk-`). You won’t be able to see it again.

---

### Step 7: Configure Environment Variables

1. Copy the example file:
   ```bash
   copy .env.example .env
   ```
   (On Mac/Linux: `cp .env.example .env`)

2. Edit `.env` and fill in:
   ```
   GOOGLE_SHEET_ID=your_sheet_id_from_step_5
   SHEET_RANGE=Sheet1!A1:Z1000
   GOOGLE_CREDENTIALS_PATH=credentials.json
   OPENAI_API_KEY=sk-your-openai-key-here
   REPORT_EMAIL_TO=executive@company.com
   ```

   - `SHEET_RANGE`: Change if your data is on a different sheet or range

---

### Step 8: First Run (Google Login)

Run the report manually:

```bash
python run_report.py
```

1. Your browser will open for Google sign-in
2. Sign in with the Gmail account that will send emails
3. Approve access to Sheets and Gmail
4. A `token.json` file will be created; you won’t need to log in again unless you revoke access

The report will be sent to `REPORT_EMAIL_TO`.

---

### Step 9: Run the Scheduler (Friday 4 PM)

To run the report automatically every Friday at 4 PM:

```bash
python scheduler.py
```

- Leave this running (e.g. in a background terminal or on a server)
- It checks every minute and runs the report at the scheduled time
- Press **Ctrl+C** to stop

To change the day/time, edit `.env`:
```
SCHEDULE_DAY=friday
SCHEDULE_TIME=16:00
```

---

## How Each Component Works

### 1. `sheet_reader.py`
- Uses Google Sheets API to read cells
- Formats rows as tab-separated text for the AI

### 2. `ai_analyzer.py`
- Sends sales data to OpenAI
- Asks for structured JSON: summary, alerts, insights, recommendations

### 3. `email_formatter.py`
- Turns the AI output into an HTML email
- Uses simple styling for readability

### 4. `gmail_sender.py`
- Uses Gmail API to send the HTML email
- Sends as the Gmail account you used in OAuth

### 5. `scheduler.py`
- Uses the `schedule` library
- Runs the report on the configured day and time

---

## Troubleshooting

| Issue | What to do |
|-------|------------|
| `GOOGLE_SHEET_ID not set` | Add `GOOGLE_SHEET_ID` to `.env` |
| `Failed to read sheet` | Check Sheet ID, sharing, and that the sheet has data |
| `OPENAI_API_KEY not set` | Add your OpenAI key to `.env` |
| `Failed to send email` | Ensure you logged in with the right Gmail account and Gmail API is enabled |
| `token.json` errors | Delete `token.json` and run again to log in again |

---

## Sample .env

```env
GOOGLE_SHEET_ID=1abc123xyz
SHEET_RANGE=Sheet1!A1:Z1000
GOOGLE_CREDENTIALS_PATH=credentials.json
OPENAI_API_KEY=sk-proj-xxxxx
REPORT_EMAIL_TO=ceo@company.com
SCHEDULE_DAY=friday
SCHEDULE_TIME=16:00
```

---

## Security Notes

- Never commit `.env` or `credentials.json` to git
- Don’t share your OpenAI API key
- Use a dedicated Gmail account if possible
- `token.json` should also stay private

---

---

## Deploy to Render (Free Tier)

See **[RENDER_DEPLOYMENT.md](RENDER_DEPLOYMENT.md)** for step-by-step instructions to deploy on Render using:

- **Web Service** (free): External cron pings `/run` every Friday at 4 PM
- **Background Worker** (paid): Scheduler runs 24/7
- **Cron Job** (paid): Direct execution on schedule

---

## License

Use freely for personal or commercial projects.
