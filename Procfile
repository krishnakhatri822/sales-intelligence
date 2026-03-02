# Procfile for deployment
# Web (Render free tier): gunicorn web:app
# Worker (Render paid): python scheduler.py
web: gunicorn web:app -b 0.0.0.0:${PORT:-10000}
worker: python scheduler.py
