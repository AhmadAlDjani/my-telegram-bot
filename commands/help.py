from telegram import Update
from telegram.ext import ContextTypes

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 **الأوامر المتاحة:**\n"
        "/start - بداية الترحيب\n"
        "/help - عرض المساعدة\n"
        "/about - عن البوت\n"
        "/echo <نص> - أعيد كلامك"
    )
