import telebot
import os
import yt_dlp

# Bot token Railway yoki local Environment Variable orqali olinadi
BOT_TOKEN = os.getenv("8235561298:AAFd_ObxlM27GJdte2PFR9yHB_esLZ2NQI0")  

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Salom! Instagram video yoki audio yuklash uchun ssilka yuboring.")

@bot.message_handler(func=lambda message: True)
def download_instagram(message):
    url = message.text
    chat_id = message.chat.id

    bot.send_message(chat_id, "Yuklanmoqda, biroz kuting...")

    ydl_opts = {
        'format': 'best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
    }

    if not os.path.exists('downloads'):
        os.makedirs('downloads')

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info_dict)
            bot.send_document(chat_id, open(filename, 'rb'))
            os.remove(filename)
    except Exception as e:
        bot.send_message(chat_id, f"Xatolik yuz berdi: {e}")

bot.infinity_polling()
