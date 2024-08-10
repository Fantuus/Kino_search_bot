from tortoise import Tortoise, fields
from tortoise.models import Model
from real_core.database.models import Eating

async def get_max_num_in_day(date, user_id):  ## если после удаление строки не сдвигать номера приёов пищи
    count = await Eating.filter(date=date, user_id=user_id).order_by('-num_in_day').first()
    if count == None:
        count = 0
    else:
        count = count.num_in_day
    return count

async def get_nums_in_day(date, user_id):
    nums_in_day = await Eating.filter(date=date, user_id=user_id).values_list('num_in_day', flat=True)
    return nums_in_day

async def get_bjym_from_db(user_id, temp_data_user_id):
    date = temp_data_user_id['date']
    num_in_day = temp_data_user_id['num_in_day']
    eating = await Eating.filter(user_id=user_id, date=date, num_in_day=num_in_day).first()
    # await cur.execute("SELECT bjym FROM eating WHERE user_id = %s AND date = %s AND num_in_day = %s", full_data)
    bjym = eating.bjym + '\n'
    return bjym
