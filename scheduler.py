from apscheduler.schedulers.asyncio import AsyncIOScheduler
from aiogram import Bot
from db import get_all_users
from utils import calculate_life_stats, generate_life_calendar
from datetime import datetime, timedelta

async def send_weekly_notification(bot: Bot):
    users = get_all_users()
    for user in users:
        stats = calculate_life_stats(user["birth_date"])
        image_path = generate_life_calendar(user["birth_date"])
        with open(image_path, "rb") as photo:
            await bot.send_photo(
                user["user_id"],
                photo,
                caption=f"📅 Ты прожил {stats['weeks']} недель. "
                        f"Вот твой календарь жизни:"
            )

def setup_scheduler(bot: Bot):
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        send_weekly_notification, "cron", day_of_week="mon", hour=10, args=[bot]
    )
    scheduler.start()