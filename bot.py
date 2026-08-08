import os

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# التوكن هنحطه بعدين في Render، مش هنا
TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("📱 الموبايلات", callback_data="phones"),
            InlineKeyboardButton("💰 الأسعار", callback_data="prices"),
        ],
        [
            InlineKeyboardButton("ℹ️ عن البوت", callback_data="about"),
            InlineKeyboardButton("📞 تواصل معنا", callback_data="contact"),
        ],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "👋 أهلاً بيك!\n\n"
        "🤖 أهلاً بيك في البوت!\n"
        "اختار من القائمة:",
        reply_markup=reply_markup
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    if query.data == "phones":
        await query.edit_message_text(
            "📱 قسم الموبايلات\n\n"
            "• Samsung\n"
            "• Xiaomi\n"
            "• Infinix\n"
            "• iPhone\n\n"
            "هنضيف الموبايلات والمواصفات بعدين."
        )

    elif query.data == "prices":
        await query.edit_message_text(
            "💰 قسم الأسعار\n\n"
            "هنضيف الأسعار هنا بعدين."
        )

    elif query.data == "about":
        await query.edit_message_text(
            "ℹ️ عن البوت\n\n"
            "بوت تيليجرام للرد التلقائي."
        )

    elif query.data == "contact":
        await query.edit_message_text(
            "📞 للتواصل معنا\n\n"
            "اكتب رسالتك وسيتم الرد عليك."
        )


def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN غير موجود")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("✅ البوت يعمل الآن...")

    app.run_polling()


if __name__ == "__main__":
    main()
