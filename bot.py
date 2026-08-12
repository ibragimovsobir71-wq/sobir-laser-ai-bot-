import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")

MENU = [
    ["🔴 Lazer haqida", "💰 Narxlar"],
    ["🪵 Materiallar", "📱 Instagram"],
    ["✈️ Telegram", "▶️ YouTube"],
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 Assalomu alaykum!\n\n"
        "🤖 Men Lazer AI botman.\n"
        "Lazer gravirovkasi, kesish, materiallar va "
        "narxlar haqida ma'lumot beraman.\n\n"
        "Kerakli bo'limni tanlang:"
    )

    keyboard = ReplyKeyboardMarkup(MENU, resize_keyboard=True)
    await update.message.reply_text(text, reply_markup=keyboard)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ Menga lazer gravirovkasi haqida savol bering.\n\n"
        "Masalan:\n"
        "• Lazer gravirovka nima?\n"
        "• Faneraga lazer bilan ishlov berish mumkinmi?\n"
        "• Gravirovka narxi qancha?"
    )


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message.text.lower()

    if "lazer haqida" in message:
        await update.message.reply_text(
            "🔴 Lazer gravirovkasi — lazer nuri yordamida "
            "material yuzasiga yozuv, rasm yoki naqsh tushirish "
            "jarayonidir.\n\n"
            "Lazer yordamida fanera, yog'och, akril va ayrim "
            "boshqa materiallarga ishlov berish mumkin."
        )

    elif "narx" in message:
        await update.message.reply_text(
            "💰 Lazer gravirovkasi narxi bir nechta omilga bog'liq:\n\n"
            "• material turi\n"
            "• buyum o'lchami\n"
            "• gravirovka maydoni\n"
            "• ish murakkabligi\n"
            "• buyurtma soni\n\n"
            "Aniq narx uchun buyum o'lchami va materialini "
            "ayting."
        )

    elif "material" in message:
        await update.message.reply_text(
            "🪵 Ko'p ishlatiladigan materiallar:\n\n"
            "• Fanera\n"
            "• Yog'och\n"
            "• Akril\n"
            "• Ayrim plastmassalar\n"
            "• Teri\n\n"
            "Materialning lazerga mosligi albatta tekshirilishi kerak."
        )

    elif "instagram" in message:
        await update.message.reply_text(
            "📱 Instagram:\n"
            "Lazer gravirovkasi sahifalarini topish uchun "
            "Instagram qidiruvida 'lazer gravirovka uzbekistan' "
            "yoki 'lazer gravirovka toshkent' deb qidiring."
        )

    elif "telegram" in message:
        await update.message.reply_text(
            "✈️ Telegram:\n"
            "Lazer gravirovkasi xizmatlari va kanallarini "
            "Telegram qidiruvida 'lazer gravirovka' deb qidiring."
        )

    elif "youtube" in message:
        await update.message.reply_text(
            "▶️ YouTube:\n"
            "Lazer gravirovkasini o'rganish uchun "
            "'laser engraving tutorial' yoki "
            "'lazer gravirovka' deb qidiring."
        )

    else:
        await update.message.reply_text(
            "🤖 Savolingizni tushunishga harakat qilaman.\n\n"
            "Masalan:\n"
            "💰 Narxi qancha?\n"
            "🪵 Qaysi materialga bo'ladi?\n"
            "🔴 Lazer gravirovka nima?"
        )


def main():
    if not TOKEN:
        raise ValueError(
            "BOT_TOKEN topilmadi. Tokenni muhit o'zgaruvchisiga qo'ying."
        )

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler)
    )

    print("Lazer AI bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
