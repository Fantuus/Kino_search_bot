# from aiogram import Bot
from aiogram.types import Message
import asyncio
import aiomysql
from var import temporary_data
from real_core.data_processing.check_correct_from_user import determine_data_from_user
from real_core.database.add_new_bjym import insert_into_table

async def new_bjym_temp(text_full: str, temp_data_user_id, user_id):
    text_lines = text_full.split('\n')
    new_temp_data_user_id_bjym = ''
    for text in text_lines:
        text = await convert_input_if_name_product(text, user_id)
        check = await determine_data_from_user(text)
        if check == False:
            print('incorrect input', text)
            return False
        else:
            # temp_data_user_id['bjym'] += check + '\n'
            new_temp_data_user_id_bjym += check + '\n'
            print('successfully one')
            # return temp_data_user_id
    temp_data_user_id['bjym'] += new_temp_data_user_id_bjym
    print('successfully all')
    return temp_data_user_id

async def new_bjym_to_db(user_id, date, num_in_day, bjym):
    await insert_into_table(user_id, date, num_in_day, bjym)
    print('successfully')


async def convert_input_if_name_product(text_line: str, user_id: str):
    text = text_line.split()
    maybe_name = ' '.join(text[:-1])
    if maybe_name in temporary_data[user_id]['products']['names_products']:
        name = maybe_name
        bjy = temporary_data[user_id]['products']['name_to_bjy'][name]
        massa = text[-1]
        bjym = f'{bjy} {massa} {name}'
        return bjym
    else:
        return text_line
