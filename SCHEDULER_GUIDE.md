# Running the Scheduler Continuously

The scheduler runs `run_weekly_report()` every Friday at 4:00 PM. The script must stay running for jobs to execute.

---

## Quick Start

```bash
python scheduler.py
```

The script enters an infinite loop and checks once per minute whether it’s time to run the report. Stop it with **Ctrl+C**.

---

## How It Works

1. `schedule.every().friday.at("16:00").do(run_weekly_report)` registers the job.
2. A `while True` loop calls `schedule.run_pending()` every 60 seconds.
3. When Friday at 16:00 arrives, `run_weekly_report()` is called.
4. The process must stay running; if you exit, no jobs run.

---

## Running Continuously

### Option 1: Terminal (Development)

Keep a terminal open and run:

```bash
python scheduler.py
```

Useful for testing. The terminal must stay open and connected.

---

### Option 2: Background on Windows (PowerShell)

```powershell
Start-Process python -ArgumentList "scheduler.py" -WindowStyle Hidden
```

Or run in a separate window:

```powershell
Start-Process python -ArgumentList "scheduler.py" -NoNewWindow
```

---

### Option 3: Task Scheduler (Windows)

1. Open **Task Scheduler**.
2. Create Basic Task → name it (e.g. Sales Report Scheduler).
3. Trigger: **When the computer starts**.
4. Action: **Start a program** → Program: `C:\path\to\python.exe`, Arguments: `scheduler.py`, Start in: project directory.
5. Finish. The task will keep the Python process running.

---

### Option 4: `nohup` (Linux / Mac)

```bash
nohup python scheduler.py > scheduler.log 2>&1 &
```

Runs in the background and survives closing the terminal. Output goes to `scheduler.log`.

---

### Option 5: Systemd Service (Linux)

Create `/etc/systemd/system/sales-scheduler.service`:

```ini
[Unit]
Description=Sales Intelligence Scheduler
After=network.target

[Service]
Type=simple
User=youruser
WorkingDirectory=/path/to/sales-intelligence-ai
ExecStart=/path/to/venv/bin/python scheduler.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Then:

```bash
sudo systemctl enable sales-scheduler
sudo systemctl start sales-scheduler
```

---

## Changing Day or Time

Edit `scheduler.py` and change the schedule line, for example:

```python
schedule.every().monday.at("09:00").do(run_weekly_report)
```

---

## Manual Run

Run the weekly report once without the scheduler:

```bash
python -c "from run_report import run_weekly_report; run_weekly_report()"
```
