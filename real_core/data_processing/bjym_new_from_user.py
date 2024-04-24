# from aiogram import Bot
from aiogram.types import Message
import asyncio
import aiomysql
# from real_main import temporary_data
# from Kino_search import main
from real_core.data_processing.check_correct_from_user import determine_data_from_user
from real_core.database.add_new_bjym import insert_into_table

async def new_bjym_temp(pool, user_id, s: str, temp_data_user_id):
    check = await determine_data_from_user(s)
    if check == False:
        print('incorrect input')
    else:
        temp_data_user_id['bjym'] += check + '\n'
        print('successfully add')
        return temp_data_user_id


async def new_bjym_to_db(pool, user_id, temp_data_user_id):
    # bjym = temp_data_user_id['bjym'].rstrip()
    await insert_into_table(pool, user_id, temp_data_user_id)
    print('successfully')


async def create_pool():
    return await aiomysql.create_pool(
        host='localhost',
        port=3306,
        user='root',
        password='lqsMY',
        db='bot_bjym',
        charset='utf8mb4'
    )
