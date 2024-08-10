import datetime
import asyncio
from aiogram import Bot
from aiogram.exceptions import TelegramForbiddenError
from real_core.database.new_user import autoupdate_status_subscription_all, update_blocked_by_user
from real_core.database.models import Users
from real_core.data_processing.print_to_user import get_all_bjym_to_user
from real_core.data_processing.bjym_edit_from_user import get_local_date

async def timer_to_subscription_verification():
    print('timer sub')
    await autoupdate_status_subscription_all()
    now = datetime.datetime.utcnow()
    next_midnight = datetime.datetime.combine(now.date() + datetime.timedelta(days=1), datetime.datetime.min.time())
    #Обновление в 00:00 по UTC +0. То есть в 03:00 по Мск, где UTC +3
    update_time = next_midnight   # + datetime.timedelta(hours=6)
    delta = update_time - now
    wait = int(delta.total_seconds())
    print('wait', wait)
    await asyncio.sleep(wait)
    wait = 24 * 60 * 60
    while True:
        await autoupdate_status_subscription_all()
        await asyncio.sleep(wait)



async def timer_until_notification(bot: Bot):
    print('timer notif')
    now = datetime.datetime.utcnow()
    now_minute = now.minute
    now_hour = now.hour
    delta_minute = 60 - now_minute
    wait = int(delta_minute * 60)
    print('wait notification', wait)
    await asyncio.sleep(wait)
    wait = 60 * 60
    while True:
        now_hour = (now_hour + 1) % 24
        print(now_hour)
        await need_notification_all(bot, now_hour)
        await asyncio.sleep(wait)



async def need_notification_all(bot: Bot, now_hour):
    users = await Users.filter(status_subscribe=1, status_notification=1, time_offset_notification_utc=now_hour)
    for user in users:
        user_id = user.user_id
        print('notification for', user_id)
        await need_notification_one(bot, user_id)


async def need_notification_one(bot: Bot, user_id):
    date = await get_local_date(user_id, 10)
    text = await get_all_bjym_to_user(user_id, date)
    rows = text.count('\n')
    try:
        if rows > 5:
            text = text.split('\n')[-5:]
            text = '\n'.join(text)
            print(text)
            await bot.send_message(chat_id=user_id, text=text, parse_mode="html")
    except TelegramForbiddenError:
        await update_blocked_by_user(user_id, 1)
