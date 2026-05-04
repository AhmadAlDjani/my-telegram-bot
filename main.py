import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
from config import BOT_TOKEN

# استيراد الأوامر من مجلد commands
from commands.start import start
from commands.help import help_command
from commands.about import about
from commands.echo import echo

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# معالج للأمر غير معروف
async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❌ أمر غير معروف. جرب /help")

# معالج للرسائل العادية (غير الأوامر)
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"📩 استلمت: {text}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # أوامر البوت
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about))
    app.add_handler(CommandHandler("echo", echo))

    # رسايل عادية (أي نص مش أمر)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    # أي أمر مش معروف (يكون دايما في الآخر)
    app.add_handler(MessageHandler(filters.COMMAND, unknown))

    logger.info("🚀 البوت اشتغل...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
