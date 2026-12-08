import os
import threading
from flask import Flask
import telebot
import yt_dlp

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

MY_AD = "\n\n📢 زموږ چینل سبسکرایب کړئ: @Prompt1ai _ @Hjiehsan"

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "سلام! د ویډیو لینک راولېږئ ترڅو هم یې ویډیو او هم یې آډیو (سندره) درته ډاونلوډ کړم." + MY_AD)

@bot.message_handler(func=lambda message: True)
def download_media(message):
    url = message.text
    if "http" not in url:
        return
    msg = bot.reply_to(message, "لږ صبر وکړئ، ویډیو او آډیو چمتو کېږي...")
    try:
        # ۱. د ویډیو ډاونلوډول
        ydl_opts_vid = {'format': 'best[ext=mp4]', 'outtmpl': 'video.mp4'}
        with yt_dlp.YoutubeDL(ydl_opts_vid) as ydl:
            ydl.download([url])
        with open('video.mp4', 'rb') as video:
            bot.send_video(message.chat.id, video, caption="🎬 ستاسو ویډیو چمتو ده!" + MY_AD)
        os.remove('video.mp4')

        # ۲. د آډیو (سندرې) ډاونلوډول
        ydl_opts_aud = {'format': 'bestaudio/best', 'outtmpl': 'audio.mp3'}
        with yt_dlp.YoutubeDL(ydl_opts_aud) as ydl:
            ydl.download([url])
        with open('audio.mp3', 'rb') as audio:
            bot.send_audio(message.chat.id, audio, caption="🎵 ستاسو آډیو چمتو ده!" + MY_AD)
        os.remove('audio.mp3')

        bot.delete_message(message.chat.id, msg.message_id)
    except Exception as e:
        bot.edit_message_text("بښنه غواړم، دا لینک ډاونلوډ نشو.", message.chat.id, msg.message_id)

if __name__ == "__main__":
    threading.Thread(target=run_web).start()
    bot.infinity_polling()
