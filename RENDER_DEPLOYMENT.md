# Render Deployment Guide

Deploy the Sales Intelligence system to Render free tier. The scheduler runs via **external cron** pinging your web service on Friday at 4 PM.

---

## Prerequisites

- GitHub/GitLab repo with this project
- Render account: [render.com](https://render.com)

---

## Option A: Render Free Tier (Recommended)

Uses a **Web Service** that spins down when idle. An **external cron** (cron-job.org, EasyCron) pings `/run` every Friday at 4 PM. The service wakes, runs the report, and spins down again.

### Step 1: Push to GitHub

```bash
git add .
git commit -m "Add Render deployment"
git push origin main
```

### Step 2: Create Web Service on Render

1. Go to [dashboard.render.com](https://dashboard.render.com)
2. **New** → **Web Service**
3. Connect your repo
4. Configure:
   - **Name:** `sales-intelligence`
   - **Runtime:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn web:app`
   - **Instance Type:** Free

### Step 3: Add Environment Variables

In **Environment** → **Add Environment Variable**, add:

| Key | Value | Notes |
|-----|-------|-------|
| `CSV_SALES_URL` | Your Google Sheets CSV export URL | Required |
| `OPENAI_API_KEY` | `sk-...` | Required |
| `EMAIL_ADDRESS` | `you@gmail.com` | SMTP sender |
| `EMAIL_APP_PASSWORD` | 16-char app password | See APP_PASSWORD_GUIDE.md |
| `REPORT_EMAIL_TO` | Director email | Primary recipient |
| `EMAIL_CC` | `team1@co.com,team2@co.com` | Optional |
| `CRON_SECRET` | Generate in Render | Required for /run |

Generate `CRON_SECRET`: Render → **Environment** → **Generate** next to a new variable named `CRON_SECRET`. Copy the value.

### Step 4: Deploy

Click **Create Web Service**. After deploy, note your URL, e.g. `https://sales-intelligence-xxxx.onrender.com`.

### Step 5: Set Up External Cron

1. Go to [cron-job.org](https://cron-job.org) (or EasyCron, etc.)
2. Create a cron job:
   - **URL:** `https://your-app.onrender.com/run`
   - **Schedule:** Every Friday at 4:00 PM (adjust timezone)
   - **Headers:** `X-API-Key: <your-CRON_SECRET>`
   - Or use query: `https://your-app.onrender.com/run?key=<CRON_SECRET>`

On the first ping after spin-down, Render may take ~30–60 seconds to wake the service.

---

## Option B: Background Worker (Paid)

If you have a paid plan, you can run the scheduler 24/7:

1. **New** → **Background Worker**
2. **Build Command:** `pip install -r requirements.txt`
3. **Start Command:** `python scheduler.py`
4. Add the same environment variables (omit `CRON_SECRET`)

The report runs every Friday at 16:00 UTC by default. Override with `SCHEDULE_DAY` and `SCHEDULE_TIME`.

---

## Option C: Cron Job (Paid)

1. **New** → **Cron Job**
2. **Schedule:** `0 16 * * 5` (Friday 4 PM UTC)
3. **Build Command:** `pip install -r requirements.txt`
4. **Start Command:** `python run_report.py weekly`
5. Add the same environment variables (omit `CRON_SECRET`)

---

## Environment Variables Summary

| Variable | Required | Description |
|----------|----------|-------------|
| `CSV_SALES_URL` | Yes | Public CSV export from Google Sheets |
| `OPENAI_API_KEY` | Yes | OpenAI API key |
| `EMAIL_ADDRESS` | Yes | SMTP sender email |
| `EMAIL_APP_PASSWORD` | Yes | Gmail/Outlook app password |
| `REPORT_EMAIL_TO` | Yes | Primary recipient (director) |
| `EMAIL_CC` | No | Comma-separated CC list |
| `CRON_SECRET` | Yes (web) | Secret for /run endpoint |
| `SCHEDULE_DAY` | No | `friday` (default) |
| `SCHEDULE_TIME` | No | `16:00` (default) |
| `LOG_DIR` | No | Default `logs` |
| `DATA_DIR` | No | Default `data` |

---

## Free Tier Notes

- **Ephemeral storage:** `data/` and `logs/` are wiped on deploy/restart. Week-over-week comparison may be empty for the first run after a restart.
- **Spin-down:** Web service sleeps after ~15 min of no requests. First cron request may be slow while it wakes.
- **Build limits:** 400 build minutes/month on free tier.
- **Runtime limits:** Free web services have usage limits; check [Render pricing](https://render.com/pricing).

---

## Start Commands Reference

| Deployment | Start Command |
|------------|---------------|
| Web (free) | `gunicorn web:app` |
| Worker (paid) | `python scheduler.py` |
| Cron (paid) | `python run_report.py weekly` |
| Manual run | `python run_report.py weekly` |
