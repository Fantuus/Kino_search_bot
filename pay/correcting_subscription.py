import datetime

from real_core.database.for_pay.payments import get_user_id_by_ind_id
from real_core.database.new_user import get_status_subscription, get_local_date, get_date_subscribe_until
from real_core.database.new_user import set_new_date_subscription, add_num_of_subscribes, set_status_subscription
from real_core.data_processing.dates_calendar import transform_date_to_ru
from aiogram import Bot
from real_core.keyboards.reply import keyboard_start

async def renew_subscription(ind_id, bot: Bot):
    user_id = await get_user_id_by_ind_id(ind_id)
    status_old = await get_status_subscription(user_id)
    if status_old == 0:
        date = await get_local_date(user_id)
        date_new = date + datetime.timedelta(days=2)
    elif status_old == 1:
        date_old = await get_date_subscribe_until(user_id)
        date_new = date_old + datetime.timedelta(days=2)
    print('new subs until:', date_new)
    await set_new_date_subscription(user_id, date_new)
    date_new_for_user = await transform_date_to_ru(date_new)
    await add_num_of_subscribes(user_id)
    await set_status_subscription(user_id, 1)
    text = f'Подписка продлена на 2 дня \nДействует до {date_new_for_user} включительно'
    await bot.send_message(chat_id=user_id, text=text, reply_markup=keyboard_start)
