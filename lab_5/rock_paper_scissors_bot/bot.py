# bot.py
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

TOKEN = "тут должен быть токен"


async def start(update: Update, context):
    keyboard = [
        [
            InlineKeyboardButton("🪨 Камень", callback_data="rock"),
            InlineKeyboardButton("📄 Бумага", callback_data="paper"),
            InlineKeyboardButton("✂️ Ножницы", callback_data="scissors")
        ]
    ]

    await update.message.reply_text(
        "Привет! Выбери свой ход:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button_handler(update: Update, context):
    query = update.callback_query
    await query.answer()

    user_choice = query.data

    bot_choice = random.choice(["rock", "paper", "scissors"])

    if user_choice == bot_choice:
        result = "🤝 Ничья!"
    elif (user_choice == "rock" and bot_choice == "scissors") or \
         (user_choice == "scissors" and bot_choice == "paper") or \
         (user_choice == "paper" and bot_choice == "rock"):
        result = "🎉 Ты победил!"
    else:
        result = "😞 Ты проиграл"

    emoji = {
        "rock": "🪨 Камень",
        "paper": "📄 Бумага",
        "scissors": "✂️ Ножницы"
    }

    message = (
        f"{result}\n\n"
        f"Твой выбор: {emoji[user_choice]}\n"
        f"Выбор бота: {emoji[bot_choice]}"
    )

    keyboard = [[InlineKeyboardButton("🔄 Сыграть ещё", callback_data="again")]]

    await query.edit_message_text(
        text=message,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def play_again(update: Update, context):
    query = update.callback_query
    await query.answer()

    keyboard = [
        [
            InlineKeyboardButton("🪨 Камень", callback_data="rock"),
            InlineKeyboardButton("📄 Бумага", callback_data="paper"),
            InlineKeyboardButton("✂️ Ножницы", callback_data="scissors")
        ]
    ]

    await query.edit_message_text(
        "Выбери свой ход:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(
        button_handler, pattern="^(rock|paper|scissors)$"))
    app.add_handler(CallbackQueryHandler(play_again, pattern="^again$"))

    app.run_polling()


if __name__ == "__main__":
    main()
