from telegram import Update
from telegram.ext import ContextTypes

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # لو المستخدم كتب /echo مرحبا بالعالم
    text = " ".join(context.args) if context.args else "ما كتبتش حاجة!"
    await update.message.reply_text(f"🔁 {text}")
