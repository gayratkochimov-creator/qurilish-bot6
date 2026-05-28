from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = "8913888349:AAFALwAyHRlU1vS1ihYZ1jcySUIrnSozD8k"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Qurilish nazorat boti ishladi ✅"
    )


app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("Bot ishga tushdi...")

app.run_polling()
