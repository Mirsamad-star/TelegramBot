from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton


button = ReplyKeyboardMarkup(
    keyboard=[
        [
        KeyboardButton(text="📝 Buyurtma berish"),
        KeyboardButton(text="📞 Aloqa / Lichka")
        ]
    ],
    resize_keyboard=True
)