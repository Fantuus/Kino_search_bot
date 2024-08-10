from aiogram.types import Message
import asyncio
import aiomysql
import datetime
from real_core.data_processing.check_correct_from_user import determine_data_from_user
from real_core.database.add_new_bjym import insert_into_table

async def get_local_date(user_id, minutes = 10):
    from real_core.database.new_user import get_time_offset
    loop = asyncio.get_running_loop()
    date_global = await loop.run_in_executor(None, datetime.datetime.utcnow)
    offset_hours = await get_time_offset(user_id)
    local_date = date_global + datetime.timedelta(hours=offset_hours) - datetime.timedelta(minutes=minutes)
    local_date = local_date.date()
    return local_date

















