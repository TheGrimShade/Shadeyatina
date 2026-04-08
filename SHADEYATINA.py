from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"Кто-то нарыгал и не убрал :P"
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_message))

app.run_polling()
