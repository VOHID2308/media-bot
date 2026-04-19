import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler,
    filters, ContextTypes
)
from config import TOKEN, ADMIN_USERNAME, CHANNEL_USERNAME
from downloader import download_video, download_audio
from recognizer import recognize_music

DOWNLOAD_PATH = "downloads"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    channel_link = f"https://t.me/{CHANNEL_USERNAME}"

    keyboard = [
        [InlineKeyboardButton("🔗 Kanalga obuna bo‘lish", url=channel_link)],
        [InlineKeyboardButton("✅ Obuna bo‘ldim", callback_data="check_subscribe")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        f"👋 Salom, {user.first_name}!\n\n"
        "Men sizga ijtimoiy tarmoqlardagi videolarni yuklab beruvchi yordamchiman.\n\n"
        "📋 Bot imkoniyatlari:\n"
        "1️⃣ Video yuklab berish\n"
        "2️⃣ Videodagi musiqani MP3 formatda chiqarish\n"
        "3️⃣ Videoda eshitilgan qo‘shiqni aniqlab, to‘liq versiyasini topish\n\n"
        "❗ Avval kanalimizga obuna bo‘ling, so‘ngra link yuborishingiz mumkin:"
    )

    await update.message.reply_text(text, reply_markup=reply_markup)


async def check_subscribe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    member = await context.bot.get_chat_member(f"@{CHANNEL_USERNAME}", user_id)

    if member.status in ["member", "creator", "administrator"]:
        await query.message.reply_text(
            "✅ Obuna tasdiqlandi!\nEndi video havolasini yuboring 🔗"
        )
    else:
        await query.message.reply_text(
            "❗ Iltimos, avval kanalga obuna bo‘ling!"
        )


# 🧩 Havola yuborilganda
async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    user = update.effective_user

    keyboard = [
        [
            InlineKeyboardButton("🎬 Video", callback_data=f"video|{url}"),
            InlineKeyboardButton("🎵 MP3", callback_data=f"audio|{url}")
        ],
        [InlineKeyboardButton("🎶 To‘liq qo‘shiqni topish", callback_data=f"recognize|{url}")],
        [InlineKeyboardButton("📩 Admin bilan bog‘lanish", url=f"https://t.me/{ADMIN_USERNAME}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"🔗 Link qabul qilindi!\nTanlang, {user.first_name}:",
        reply_markup=reply_markup
    )


# 🧩 Tugmalarni qayta ishlash
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data.split("|")
    action = data[0]
    url = data[1]

    if action == "video":
        msg = await query.message.reply_text("⏳ Video yuklanmoqda, biroz kuting...")
        file_path = download_video(url)
        await msg.edit_text("✅ Yuklab olindi! Yuborilmoqda...")
        await query.message.reply_video(video=open(file_path, "rb"))
        os.remove(file_path)

    elif action == "audio":
        msg = await query.message.reply_text("🎧 Audio yuklanmoqda...")
        file_path = download_audio(url)
        await msg.edit_text("✅ Tayyor! Yuborilmoqda...")
        await query.message.reply_audio(audio=open(file_path, "rb"))
        os.remove(file_path)

    elif action == "recognize":
        msg = await query.message.reply_text("🎶 Musiqa aniqlanmoqda...")
        file_path = download_audio(url)
        result = recognize_music(file_path)
        await msg.edit_text(result)
        os.remove(file_path)


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_subscribe, pattern="check_subscribe"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_link))
    app.add_handler(CallbackQueryHandler(button_callback))

    app.run_polling()


if __name__ == "__main__":
    main()
