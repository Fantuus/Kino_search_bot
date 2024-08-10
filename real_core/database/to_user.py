from tortoise import Tortoise, fields
from tortoise.models import Model
from real_core.database.models import Eating, Users
from real_core.data_processing.bjym_edit_from_user import get_local_date
from aiogram import Bot
from real_core.keyboards.reply import keyboard_restart
from aiogram.exceptions import TelegramForbiddenError
from real_core.database.new_user import update_blocked_by_user

async def get_all_bjym_from_db_tort(user_id, date):
    eatings = await Eating.filter(user_id=user_id, date=date).order_by('num_in_day')
    return eatings

async def get_one_bjym_from_db_tort(user_id, date, num_in_day):
    eating_num_in_day = await Eating.filter(user_id=user_id, date=date, num_in_day=num_in_day).first()
    return eating_num_in_day


async def print_restart_all(bot: Bot, text):
    users = await Users.filter(status_subscribe=1)
    for user in users:
        user_id = user.user_id
        try:
            print(user_id)
            await bot.send_message(chat_id=user_id, text=text, reply_markup=keyboard_restart)
        except TelegramForbiddenError:
            await update_blocked_by_user(user_id, 1)

