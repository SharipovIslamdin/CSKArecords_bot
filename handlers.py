from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        ["🏊 Рекорды", "👤 Спортсмены"],
        ["📊 Рейтинг", "📈 Прогресс"],
        ["ℹ️ О команде"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "Добро пожаловать!",
        reply_markup=reply_markup
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    if text == "🏊 Рекорды":
        await update.message.reply_text("Здесь скоро будут рекорды команды.")

    elif text == "👤 Спортсмены":
        await update.message.reply_text("Раздел спортсменов.")

    elif text == "📊 Рейтинг":
        await update.message.reply_text("Рейтинг команды.")

    elif text == "📈 Прогресс":
        await update.message.reply_text("Графики прогресса.")

    elif text == "ℹ️ О команде":
        await update.message.reply_text("История команды.")