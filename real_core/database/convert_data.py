# from real_main import pool
# import aiogram

import aiomysql
import asyncio
import datetime

import asyncio
from tortoise import Tortoise, fields
from tortoise.models import Model
from real_core.database.models import Eating

async def user_input_to_add_db(pool, user_id, bjym):
    date = temporary_data[user_id]['date']
    num_in_day = temporary_data[user_id]['num_in_day']
    return [user_id, date, num_in_day, bjym]


async def count_num_in_day(date, user_id):
    # async with pool.acquire() as conn:
    #     async with conn.cursor() as cur:
    #         await cur.execute("SELECT COUNT(*) FROM eating where user_id = %s AND date = %s", (user_id, date))
    #         rows = await cur.fetchall()
    #         return rows[0][0]
    await Tortoise.init(
        db_url='mysql://root:lqsMY@localhost:3306/bot_bjym',
        modules={'models': ['real_core.database.models']},
    )
    await Tortoise.generate_schemas()

    count = await Eating.filter(date=date, user_id=user_id).count()
    print(f"Число строк в таблице 'eating': {count}")

    await Tortoise.close_connections()
    return count


async def get_bjym_from_db(pool, user_id, temp_data_user_id):
    date = temp_data_user_id['date']
    num_in_day = temp_data_user_id['num_in_day']
    full_data = [user_id, date, num_in_day]
    async with pool.acquire() as conn:
        async with conn.cursor() as cur:
            await cur.execute("SELECT bjym FROM eating WHERE user_id = %s AND date = %s AND num_in_day = %s", full_data)
            c = await cur.fetchone()
            c = c[0] + '\n'
    return c
