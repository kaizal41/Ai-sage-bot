import os
import threading
from flask import Flask
from groq import Groq
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters

app = Flask(__name__)
@app.route('/')
def home(): return "Sage is Online!"

BOT_TOKEN = os.environ.get("BOT_TOKEN")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

async def ai_chat(update, context):
    try:
        chat = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "system", "content": "You are 'The Crypto Sage'. Use natural Myanmar language."},
                      {"role": "user", "content": update.message.text}]
        )
        await update.message.reply_text(chat.choices[0].message.content)
    except:
        await update.message.reply_text("ခေတ္တနားနေတယ် လူလေး။")

async def start(update, context):
    await update.message.reply_text("မင်္ဂလာပါ၊ ပညာရှိကြီး ရောက်ပြီ။")

def run_bot():
    application = ApplicationBuilder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), ai_chat))
    application.run_polling()

if __name__ == '__main__':
    # Bot ကို background မှာ run မယ်
    threading.Thread(target=run_bot, daemon=True).start()
    # Flask ကို main thread မှာ run မယ်
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
