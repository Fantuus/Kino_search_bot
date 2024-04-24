# from aiogram import Bot
from aiogram.types import Message
import asyncio
import aiomysql
# from real_main import temporary_data
# from Kino_search import main
from real_core.data_processing.check_correct_from_user import determine_data_from_user
from real_core.database.add_new_bjym import insert_into_table

async def edit_bjym_temp(pool, user_id, s: str, temp_data_user_id):
    check = await determine_data_from_user(s)
    if check == False:
        print('incorrect input')
    else:
        temp_data_user_id['bjym'] += check + '\n'
        print('successfully add')
        return temp_data_user_id

















