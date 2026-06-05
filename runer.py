import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram import types
# Tugmalar uchun kerakli modullarni qo'shdik
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from ReplayKeyboad import button
TOKEN = "8896432673:AAFppheTnTzFMyVM7Zui2beZqw1-DHQvla0"

ADMIN_ID = 7500183115 

dp = Dispatcher()



@dp.message(Command("start"))
async def start(message: types.Message):
 
    await message.answer(
        f"👋 Salom! {message.from_user.full_name} Botimizga xush kelibsiz.\n\n"
        f"Bu yerda siz oʻz loyihalaringiz boʻyicha takliflar kiritishingiz, buyurtma berishingiz yoki savollaringizni qoldirishingiz mumkin.\n\n"
        f"Pastdagi tugmalardan birini tanlang 👇",
        reply_markup=button()
    )



@dp.message(lambda message: F.text == "📞 Aloqa / Lichka")
async def show_contact(message: types.Message):
    await message.answer(
        "👤 **Men bilan bog'lanish: +998 90 053 55 58\n\n"
        "To'g'ridan-to'g'ri shaxsiy profilimga yozishingiz mumkin:\n"
        "👉 @mirzaliyevvvs\n\n"
        "Yoki shunchaki shu yerda xabaringizni yozib qoldiring, men adminga yetkazaman!"
    )



@dp.message()
async def forward_to_admin(message: types.Message, bot: Bot):
    if message.from_user.id == ADMIN_ID:
        await message.answer("Siz adminsiz. Mijozlardan xabar kelsa, shu yerga tushadi.")
        return

   
    if message.text == "📝 Buyurtma berish":
        await message.answer("📥 Marhamat, loyihangiz haqida batafsil ma'lumot yozib qoldiring (masalan: qanday bot yoki sayt kerak). Men uni ko'rib chiqib javob beraman!")
        return


    await message.answer("Rahmat! Xabaringiz qabul qilindi. Tez orada siz bilan bog'lanaman.")

    
    await bot.send_message(
        chat_id=ADMIN_ID,
        text=f"🔔 **Yangi murojaat!**\n\n"
             f"👤 Kimdan: {message.from_user.full_name}\n"
             f"🔗 Username: @{message.from_user.username if message.from_user.username else 'Mavjud emas'}\n"
             f"🆔 ID: {message.from_user.id}\n\n"
             f"📝 Xabar matni:\n{message.text}"
    )


async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())