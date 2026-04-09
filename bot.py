import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8221587114:AAH06I15fj6gOp42RXArUohIFEK5LogqfK4"
GROUP_LINK = "https://t.me/+ZRbyTpx4zmkxYjA0"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def handle_channel_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.channel_post
    if not message:
        return
    
    chat_id = message.chat_id
    message_id = message.message_id
    
    text = f'<a href="{GROUP_LINK}">Our chat for communication ⚡</a>'
    keyboard = [[InlineKeyboardButton("Join", url=GROUP_LINK)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await context.bot.send_message(
            chat_id=chat_id,
            text=text,
            parse_mode="HTML",
            reply_markup=reply_markup,
            reply_to_message_id=message_id
        )
        logger.info(f"Comment posted under message {message_id}")
    except Exception as e:
        logger.error(f"Error: {e}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, handle_channel_post))
    logger.info("Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
