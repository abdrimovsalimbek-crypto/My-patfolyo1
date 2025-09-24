from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Salom! Men sizning botingizman.')

if __name__ == '__main__':
    app = ApplicationBuilder().token('SIZNING_BOT_TOKENINGIZ').build()

    app.add_handler(CommandHandler('start', start))

    print("Bot ishga tushdi...")
    app.run_polling()
