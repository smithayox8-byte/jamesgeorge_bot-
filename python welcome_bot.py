"""
JAMESGEORGE ADS EXPERT — Telegram Welcome Bot
-----------------------------------------------
Sends a welcome message + service intro to anyone who starts a chat
with your bot (i.e. clicks the bot / hits "Start").

SETUP
1. Install the library:
     pip install python-telegram-bot --upgrade

2. Get a bot token from @BotFather on Telegram:
     - Open a chat with @BotFather
     - Send /newbot (or use an existing bot's token)
     - Copy the token it gives you

3. Paste your token below where it says "PASTE_YOUR_BOT_TOKEN_HERE",
   or set it as an environment variable called BOT_TOKEN.

4. Run the bot:
     python welcome_bot.py

   Keep this running (on your computer, a VPS, or a service like
   Railway/Render) so the bot stays online and can respond.

That's it — every user who taps "Start" (or sends /start) will get
the welcome message below automatically.
"""

import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ---------------------------------------------------------------
# 1. YOUR BOT TOKEN
# ---------------------------------------------------------------
BOT_TOKEN = os.environ.get("BOT_TOKEN", "PASTE_YOUR_BOT_TOKEN_HERE")

# ---------------------------------------------------------------
# 2. YOUR WELCOME MESSAGE — edit this however you like
# ---------------------------------------------------------------
WELCOME_MESSAGE = (
    "👋 Welcome to *JAMESGEORGE ADS EXPERT*!\n\n"
    "I help forex and crypto traders get their *Telegram Ad campaigns "
    "approved*, fix prohibited-content flags, and turn ad spend into "
    "real sales — without breaking Telegram's policy.\n\n"
    "Here's what I can help with:\n"
    "• Getting rejected ads approved\n"
    "• Fixing prohibited-content flags\n"
    "• Setting up compliant ad campaigns from scratch\n"
    "• Building funnels that actually convert\n\n"
    "Send me a message anytime with your rejected ad or campaign "
    "brief, and I'll get back to you with a straight answer on "
    "what's blocking approval — and how to fix it."
)

# ---------------------------------------------------------------
# Logging (helpful for seeing activity / debugging)
# ---------------------------------------------------------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Fires whenever a user starts/opens a chat with the bot."""
    user = update.effective_user
    logger.info(f"New user started the bot: {user.id} ({user.username})")
    await update.message.reply_text(WELCOME_MESSAGE, parse_mode="Markdown")


def main():
    if BOT_TOKEN == "PASTE_YOUR_BOT_TOKEN_HERE":
        raise SystemExit(
            "\n\nERROR: You need to add your bot token first.\n"
            "Open welcome_bot.py and replace PASTE_YOUR_BOT_TOKEN_HERE "
            "with the token @BotFather gave you (or set the BOT_TOKEN "
            "environment variable).\n"
        )

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("Bot is running. Press Ctrl+C to stop.")
    app.run_polling()


if __name__ == "__main__":
    main()
