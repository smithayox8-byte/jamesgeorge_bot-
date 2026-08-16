"""
JAMESGEORGE ADS EXPERT — Telegram Welcome Bot
------------------------------------------------
Sends a welcome message with quick-action buttons to anyone
who starts the bot.

SETUP:
1. Talk to @BotFather on Telegram -> /newbot -> follow the prompts
   -> copy the API token it gives you.
2. Install the library:
       pip install python-telegram-bot --upgrade
3. Paste your token into BOT_TOKEN below (or set it as an
   environment variable called BOT_TOKEN).
4. Run:
       python telegram_bot.py
5. Open your bot in Telegram and tap "Start".

This uses polling, so it runs from any machine or free host
(Render, Railway, PythonAnywhere, a VPS, etc.) with no domain
or webhook setup required.
"""

import logging
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "PASTE_YOUR_BOT_TOKEN_HERE")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


WELCOME_TEXT = (
    "👋 *Welcome to JAMESGEORGE ADS EXPERT*\n\n"
    "I help forex and crypto traders get their *Telegram Ads approved* "
    "and turn ad spend into real sales — without breaking Telegram's policy.\n\n"
    "What would you like help with?"
)

MAIN_MENU = InlineKeyboardMarkup(
    [
        [InlineKeyboardButton("🚫 Why my ad got rejected", callback_data="rejected")],
        [InlineKeyboardButton("✅ How to get approved", callback_data="approved")],
        [InlineKeyboardButton("📈 Sales tips for traders", callback_data="sales")],
        [InlineKeyboardButton("🗣 Talk to James", callback_data="contact")],
    ]
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Fires every time a user taps Start (or sends /start)."""
    user = update.effective_user
    text = WELCOME_TEXT
    if user and user.first_name:
        text = f"👋 *Welcome, {user.first_name}!*\n\n" + WELCOME_TEXT.split("\n\n", 1)[1]

    await update.message.reply_text(
        text, reply_markup=MAIN_MENU, parse_mode="Markdown"
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles taps on the inline menu buttons."""
    query = update.callback_query
    await query.answer()

    replies = {
        "rejected": (
            "Most rejections come down to one of six things: prohibited "
            "wording, a landing page mismatch, an unverified channel, "
            "wrong targeting, a billing issue, or misleading creative.\n\n"
            "Send me a screenshot of your rejection notice and I'll tell you which one it is."
        ),
        "approved": (
            "To get approved on the first try:\n"
            "1. Verify your account and channel\n"
            "2. Write compliant, non-guarantee ad copy\n"
            "3. Match your landing page to the ad exactly\n"
            "4. Target deliberately\n"
            "5. Start with a conservative budget\n\n"
            "Want a full audit of your setup? Tap 'Talk to James' below."
        ),
        "sales": (
            "For traders, approval is step one — sales come from:\n"
            "• Leading with education, not promises\n"
            "• A compliant, transparent landing page\n"
            "• A value-first channel before you sell\n"
            "• A retargeting funnel, not a single ad click\n\n"
            "Want a breakdown for your specific offer?"
        ),
        "contact": (
            "You can reach James directly here: @your_username\n"
            "(Replace this with your real Telegram handle or booking link.)"
        ),
    }

    await query.edit_message_text(
        text=replies.get(query.data, "Something went wrong — try /start again."),
        parse_mode="Markdown",
    )


def main() -> None:
    if BOT_TOKEN == "PASTE_YOUR_BOT_TOKEN_HERE":
        raise SystemExit(
            "Set your bot token first — either edit BOT_TOKEN in this file "
            "or set the BOT_TOKEN environment variable."
        )

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    logger.info("Bot is running. Press Ctrl+C to stop.")
    app.run_polling()


if __name__ == "__main__":
    main()
