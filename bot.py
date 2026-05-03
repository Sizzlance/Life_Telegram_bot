from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import FSInputFile, WebAppInfo

import asyncio
from datetime import datetime
from config import TOKEN
from db import init_db, save_user, get_user
from utils import calculate_life_stats, generate_life_calendar
import os


bot = Bot(TOKEN)
dp = Dispatcher()

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Моя статистика 📊"), KeyboardButton(text="Календарь жизни 🗓️")]
    ],
    resize_keyboard=True
)


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Я — твой календарь жизни. "
        "Напиши дату рождения в формате ДД.ММ.ГГГГ:",
        reply_markup=main_kb
    )


@dp.message(F.text.regexp(r"\d{2}\.\d{2}\.\d{4}"))
async def handle_birthdate(message: types.Message):
    try:
        birth_date = datetime.strptime(message.text, "%d.%m.%Y")
        save_user(message.from_user.id, birth_date)
        await message.answer(
            "✅ Данные сохранены! Теперь ты будешь получать уведомления.",
            reply_markup=main_kb
        )
    except ValueError:
        await message.answer("❌ Неверный формат даты! Попробуй ещё раз.")

@dp.message(F.text == "Моя статистика 📊")
async def show_stats(message: types.Message):
    user = get_user(message.from_user.id)
    if not user:
        await message.answer("Сначала укажи дату рождения!")
        return

    stats = calculate_life_stats(user["birth_date"])
    await message.answer(
        f"📅 Ты прожил:\n"
        f"• {stats['days']} дней\n"
        f"• {stats['weeks']} недель\n"
        f"• {stats['months']} месяцев\n"
        f"• {stats['years']} лет\n\n"
        f"⏳ Сегодня: {stats['percentage']}% твоей жизни."
    )


@dp.message(F.text == "Календарь жизни 🗓️")
async def show_calendar(message: types.Message):
    try:
        user = get_user(message.from_user.id)
        if not user:
            return await message.answer("Сначала укажи дату рождения через /start!")

        image_path = generate_life_calendar(user["birth_date"])

        if not os.path.exists(image_path):
            return await message.answer("Не удалось создать календарь")

        photo = FSInputFile(image_path)
        await message.answer_photo(
            photo,
            caption=f"📅 Календарь жизни (родился: {user['birth_date'].strftime('%d.%m.%Y')})"
        )

        try:
            os.remove(image_path)
        except:
            pass

    except Exception as e:
        print(f"[ERROR] Calendar error: {str(e)}")
        await message.answer("Произошла ошибка при создании календаря")

async def main():
    await init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())