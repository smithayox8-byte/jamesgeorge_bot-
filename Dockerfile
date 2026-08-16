# Simple Dockerfile for the JAMESGEORGE ADS EXPERT Telegram welcome bot
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY welcome_bot.py .

# BOT_TOKEN is read at runtime from Railway's Variables tab —
# it does NOT need to be passed in during the build.
CMD ["python", "welcome_bot.py"]
