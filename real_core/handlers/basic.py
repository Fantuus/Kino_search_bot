# from aiogram import Bot
from aiogram.types import Message
# from Kino_search import main
from real_core.data_processing.bjym_new_from_user import new_bjym_temp, new_bjym_to_db
# import Kino_search
from real_core.keyboards.reply import keyboard_start, keyboard_eating_today_func, keyboard_new_eating_func, \
    keyboard_edit_eating_func, keyboard_calendar_func, keyboard_day_of_calendar_func, \
    keyboard_from_day_calendar_select_eating_func, keyboard_calendar_days_in_month
# from print_from_db import Print_res
import datetime
from real_core.data_processing.dates_calendar import get_dates_all, group_dates_and_month


previous_messages = {}



async def get_start(message: Message):
    # await bot.send_message(message.from_user.id, f'Hello {message.from_user.first_name}')
    res_text = f'Я самостоятельный и автономный бот, правда, иногда мне лень работать корректно.\n'\
               f'Но это временно. Всё впереди. Успех неизбежен!'
    await message.answer(f'Приветствую, <b>{message.from_user.first_name}</b>!\n'
                         f'{res_text}', parse_mode="html", reply_markup=keyboard_start)


async def start_menu(message: Message):
    await message.answer(f'Стартовое меню доступно', reply_markup=keyboard_start)


async def get_eating_today(message: Message, num_in_day):#, bot: Bot):
    print('в функции: ', num_in_day)
    await message.answer(f'Покушал или что-то вспомнил?', reply_markup=keyboard_eating_today_func(num_in_day))


async def get_new_eating(message: Message, user_id, temp_data_user_id):#, bot: Bot):
    global previous_messages
    date = temp_data_user_id['date']
    num_in_day = temp_data_user_id['num_in_day']
    previous_messages[user_id] = {'date': date, 'num_in_day': num_in_day, 'bjym': ''}
    await message.answer(f'Введите Б Ж У масса (название) \n*Это добавление продукта в только что созданном приёме пищи*', reply_markup=keyboard_new_eating_func())


async def get_eating_end_changing(message: Message, pool, user_id, temp_data_user_id):#, bot: Bot):
    print('Заношу в базу')
    await new_bjym_to_db(pool, user_id, temp_data_user_id)
    await message.answer(f'Данные возможно сохранены \n*в только что созданном приёме пищи*', reply_markup=keyboard_start)

async def get_eating_again(message: Message):#, bot: Bot):
    await message.answer(f'Введите весь приём пищи заново, отдельно каждый продукт \nВведите Б Ж У масса (название) \n*Это добавление продукта в только что созданном приёме пищи*')

async def get_eating_again_add(message: Message):#, bot: Bot):
    await message.answer(f'Добавлен продукт Б Ж У М (название) \n*Это добавление продукта в только что созданном приёме пищи. Режим заполнения заново*',reply_markup=keyboard_new_eating_func())

async def get_eating_new_product(message: Message, pool, user_id, temp_data_user_id):#, bot: Bot):
    print('Добавляю', message.text)
    print(2, temp_data_user_id)
    temp_data_user_id = await new_bjym_temp(pool, user_id, message.text, temp_data_user_id)
    await message.answer(f'Добавлен продукт Б Ж У М (название) \n*Это добавление продукта в только что созданном приёме пищи*', reply_markup=keyboard_new_eating_func())



async def get_edit_eating(message: Message):#, bot: Bot):
    await message.answer(f'Вы выбрали приём пищи Х. В него уже входит: \nКартошка без пюрешки Б Ж У М', reply_markup=keyboard_edit_eating_func())

async def get_edit_eating_new_product(message: Message):#, bot: Bot):
    await message.answer(f'*Это старые продукты* \nВведите Б Ж У масса (название) \n*Это добавление продукта в ранее созданном приёме пищи*', reply_markup=keyboard_new_eating_func())

async def get_edit_eating_new_product_add(message: Message):#, bot: Bot):
    await message.answer(f'Добавлен продукт Б Ж У М (название) \n*Это добавление продукта в ранее созданном приёме пищи*', reply_markup=keyboard_new_eating_func())

async def get_edit_eating_end_changing(message: Message):#, bot: Bot):
    await message.answer(f'Изменённые данные возможно сохранены \n*в ранее созданном приёме пищи*', reply_markup=keyboard_start)

async def get_edit_eating_again(message: Message):#, bot: Bot):
    await message.answer(f'Заменяем весь приём пищи. Введите весь приём пищи заново, отдельно каждый продукт \nВведите Б Ж У масса (название) \n*Это добавление продукта в ранее созданном приёме пищи*')

async def get_edit_eating_again_add(message: Message):#, bot: Bot):
    await message.answer(f'Добавлен продукт Б Ж У М (название) \n*Это добавление продукта в ранее созданном приёме пищи. Режим редактирования, заполнение заново*',reply_markup=keyboard_new_eating_func())




async def get_calendar(message: Message, pool):#, bot: Bot):
    user_id = message.from_user.id
    dates = await group_dates_and_month(pool, user_id)
    await message.answer(f'Выберите интересующий день', reply_markup=keyboard_calendar_func(dates))

async def get_day_of_calendar(message: Message):#, bot: Bot):
    await message.answer(f'Выбран день 0000. Что будем с ним делать?', reply_markup=keyboard_day_of_calendar_func())

async def get_calendar_select_eating_for_change(message: Message):#, bot: Bot):
    await message.answer(f'Вот ваши приёмы пищи в тот день', reply_markup=keyboard_from_day_calendar_select_eating_func())

async def get_day_of_calendar_can_change(message: Message):#, bot: Bot):
    await message.answer(f'Выбран день Сегодня/Вчера. Что будем с ним делать?', reply_markup=keyboard_day_of_calendar_func())

async def get_day_of_calendar_cannot_change(message: Message):#, bot: Bot):
    await message.answer(f'Вот что вы ели в тот день: \nЧёрная смородина \nТыква \nИ ещё оооочень много инфы за весь день', reply_markup=keyboard_start)

async def get_edit_day_of_calendar(message: Message):#, bot: Bot):
    await message.answer(f'Как будем менять день? \n*Из календаря*', reply_markup=keyboard_calendar_func())

async def get_days_of_calendar_cannot_change(message: Message, dates):#, bot: Bot):
    await message.answer(f'Выберите день этого месяца', reply_markup=keyboard_calendar_days_in_month(dates))






async def get_search(message: Message):#, bot: Bot):
    res_text = f'Научись использовать интеренет, а потом возвращайся'
    await message.answer(f'{res_text}', reply_markup=keyboard_start)


async def get_info_bot(message: Message):#, bot: Bot):
    res_text = f'Я самостоятельный и автономный бот, правда, иногда мне лень работать корректно.\n' \
               f'Но это временно. Всё впереди. Успех неизбежен!'
    await message.answer(f'Приветствую, <b>{message.from_user.first_name}</b>!\n'
                         f'{res_text}', parse_mode="html", reply_markup=keyboard_start)