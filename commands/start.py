from telegram import Update
from telegram.ext import ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"👋 أهلًا {user.first_name}!\n"
        f"أنا بوت تجريبي شغّال من Termux.\n"
        f"جرب /help عشان تشوف الأوامر."
    )
