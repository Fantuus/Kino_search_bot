import datetime
from real_core.data_processing.bjym_edit_from_user import get_local_date
from tortoise import Tortoise, fields
from tortoise.models import Model
from aiogram import Bot
from real_core.database.models import Users
from aiogram.exceptions import TelegramForbiddenError


async def add_new_user(user_id, username, first_name, last_name):
    is_new = await check_is_new_user(user_id)
    if is_new == 0:
        print('add new user to table')
        have_test_days = datetime.timedelta(days=3)
        first_start = datetime.datetime.now()
        subscribe_until = first_start + have_test_days
        await insert_new_user(user_id, subscribe_until.date(), first_start.date(), username, first_name, last_name)
    elif await check_is_actual_username(user_id, username) == False:
        print('update username')
        await set_new_username(user_id, username, first_name, last_name)

    # async with pool.acquire() as conn:
    #     async with conn.cursor() as cur:
    #         await cur.execute("INSERT INTO users (user_id, subscribe_until, first_start, username, first_name) "
    #                           "SELECT %s, %s, %s, %s, %s "
    #                           "WHERE NOT EXISTS "
    #                           "(SELECT * FROM users WHERE user_id = %s)",
    #                           (user_id, subscribe_until, first_start, username, first_name, user_id))
    #         await conn.commit()



async def check_is_new_user(user_id):
    return await Users.filter(user_id=user_id).count()

async def insert_new_user(user_id, subscribe_until, first_start, username, first_name, last_name):
    print('last_name:', last_name)
    if last_name != None:
        await Users.create(user_id=user_id, subscribe_until=subscribe_until, first_start=first_start, username=username, first_name=first_name, last_name=last_name)
    else:
        await Users.create(user_id=user_id, subscribe_until=subscribe_until, first_start=first_start, username=username, first_name=first_name)


async def check_is_actual_username(user_id, username):
    old = await Users.filter(user_id=user_id).first()
    return old.username == username

async def set_new_username(user_id, username, first_name, last_name):
    await Users.filter(user_id=user_id).update(username=username, first_name=first_name, last_name=last_name)


async def set_new_time_zone(user_id, new_time_zone):
    await Users.filter(user_id=user_id).update(time_zone=new_time_zone)
    #await cur.execute("UPDATE users SET time_zone = %s WHERE user_id = %s", (new_time_zone, user_id))


async def set_new_time_delta(user_id, new_time_delta):
    await Users.filter(user_id=user_id).update(time_delta=new_time_delta)
    #await cur.execute("UPDATE users SET time_delta = %s WHERE user_id = %s", (new_time_delta, user_id))


async def get_time_zone_delta(user_id):
    user = await Users.filter(user_id=user_id).first()
    #await cur.execute("SELECT time_zone, time_delta FROM users WHERE user_id = %s ", user_id)
    time_zone = user.time_zone
    time_delta = user.time_delta
    return time_zone, time_delta



async def set_new_time_offset(user_id, new_time_offset):
    await Users.filter(user_id=user_id).update(time_offset=new_time_offset)
    #await cur.execute("UPDATE users SET time_offset = %s WHERE user_id = %s", (new_time_offset, user_id))


async def get_time_offset(user_id):
    user = await Users.filter(user_id=user_id).first()
    #await cur.execute("SELECT time_offset FROM users WHERE user_id = %s ", user_id)
    time_offset = user.time_offset
    return int(time_offset)


async def set_new_time_notification(user_id, new_time_notification, new_status):
    await Users.filter(user_id=user_id).update(status_notification=new_status, time_notification_local=new_time_notification)

async def get_time_notification(user_id):
    user = await Users.filter(user_id=user_id).first()
    time_zone = user.time_zone
    time_notification_local = user.time_notification_local
    return time_zone, time_notification_local


async def set_new_time_offset_notification(user_id, new_time_offset_notification_utc):
    await Users.filter(user_id=user_id).update(time_offset_notification_utc=new_time_offset_notification_utc)


async def set_new_date_subscription(user_id, new_subscribe_until):
    await Users.filter(user_id=user_id).update(subscribe_until=new_subscribe_until)
    #await cur.execute("UPDATE users SET subscribe_until = %s WHERE user_id = %s", (new_subscribe_until, user_id))



async def get_date_subscribe_until(user_id):
    user = await Users.filter(user_id=user_id).first()
    #await cur.execute("SELECT subscribe_until FROM users WHERE user_id = %s ", user_id)
    subscribe_until = user.subscribe_until  #date_new
    return subscribe_until


async def add_num_of_subscribes(user_id):
    user = await Users.filter(user_id=user_id).first()
    #await cur.execute("SELECT num_of_subscribes FROM users WHERE user_id = %s ", user_id)
    num_of_subscribes = user.num_of_subscribes
    new_num_of_subscribes = num_of_subscribes + 1
    await Users.filter(user_id=user_id).update(num_of_subscribes=new_num_of_subscribes)
    # await cur.execute("UPDATE users SET num_of_subscribes = %s WHERE user_id = %s",(new_num_of_subscribes, user_id))


async def set_status_subscription(user_id, status: int):
    await Users.filter(user_id=user_id).update(status_subscribe=status)
    #await cur.execute("UPDATE users SET status_subscribe = %s WHERE user_id = %s", (status, user_id))


async def get_status_subscription(user_id):
    user = await Users.filter(user_id=user_id).first()
    #await cur.execute("SELECT status_subscribe FROM users WHERE user_id = %s ", user_id)
    status_subscribe = None
    if user:
        status_subscribe = user.status_subscribe
    return status_subscribe



async def autoupdate_status_subscription_one(user_id):
    subscribe_until = await get_date_subscribe_until(user_id)
    local_date = await get_local_date(user_id)
    try:
        if local_date > subscribe_until:
            print('обнулил статус', user_id)
            await Users.filter(user_id=user_id).update(status_subscribe=0)
            #await cur.execute("UPDATE users SET status_subscribe = %s WHERE user_id = %s", (0, user_id))
    except TelegramForbiddenError:
        await update_blocked_by_user(user_id, 1)


async def autoupdate_status_subscription_all():
    users = await Users.filter(status_subscribe=1)
    #await cur.execute("SELECT user_id FROM users WHERE status_subscribe = %s", 1)
    for user in users:
        user_id = user.user_id
        await autoupdate_status_subscription_one(user_id)


async def update_blocked_by_user(user_id, new_status):
    await Users.filter(user_id=user_id).update(blocked_by_user=new_status)
