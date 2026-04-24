import requests
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

TELEGRAM_BOT_TOKEN = "8734242344:AAETKzfNb2aNOUIZO2PvtM7mKmfo3Zix43Q"
REMOVE_BG_API_KEY = "SHxaeVaJF1L1c2YLgBidGw1g"

# 🔥 START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🖼 Remove Background"],
        ["ℹ️ Help", "⭐ Upgrade"],
        ["📞 Contact"]
    ]

    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "👋 Hi!\n\nI remove background from photos in seconds ⚡\n\n📸 Send me a photo or use the button 👇",
        reply_markup=reply_markup
    )

# 🔥 BUTTON HANDLER
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🖼 Remove Background":
        await update.message.reply_text("📸 Send me a photo!")

    elif text == "ℹ️ Help":
        await update.message.reply_text("Just send a photo and I will remove its background.")

    elif text == "⭐ Upgrade":
        await update.message.reply_text("💎 Premium coming soon...")

    elif text == "📞 Contact":
        await update.message.reply_text("Contact: @thejsynee")  # ✅ FIXED HERE

# 🔥 PHOTO HANDLER
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⏳ Processing...")

    photo = update.message.photo[-1]
    file = await context.bot.get_file(photo.file_id)

    await file.download_to_drive("input.jpg")

    response = requests.post(
        "https://api.remove.bg/v1.0/removebg",
        files={"image_file": open("input.jpg", "rb")},
        data={"size": "auto"},
        headers={"X-Api-Key": 'SHxaeVaJF1L1c2YLgBidGw1g'},
    )

    if response.status_code == 200:
        with open("output.png", "wb") as out:
            out.write(response.content)

        await update.message.reply_photo(photo=open("output.png", "rb"))
    else:
        await update.message.reply_text("❌ Error removing background")

# 🔥 APP
app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

print("🤖 Bot is running...")
app.run_polling()