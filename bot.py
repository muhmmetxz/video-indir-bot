# video-indir-bot - 2025 Güncel - Instagram/TikTok/YouTube/Twitter
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp
import os

# BOT TOKENINI BURAYA YAZ
TOKEN = "BURAYA_BOTFATHER_TOKENINI_YAZ"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Link at, videoyu indireyim la! 🔥\n"
        "Instagram, TikTok, YouTube Shorts, Twitter/X hepsi çalışır\n"
        "1080p + sesli + reklamsız"
    )

async def indir(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    msg = await update.message.reply_text("İndiriliyor... ⏳")

    ydl_opts = {
        'format': 'best[height<=1080]',
        'outtmpl': 'video.%(ext)s',
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        await update.message.reply_video(open(filename, 'rb'), caption="İndirildi la! 🔥")
        os.remove(filename)
        await msg.delete()
    except:
        await msg.edit_text("Link geçersiz veya desteklenmiyor la 😤")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, indir))

print("Bot çalışıyor!")
app.run_polling()