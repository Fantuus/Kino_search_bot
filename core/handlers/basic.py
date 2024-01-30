from aiogram import Bot
from aiogram.types import Message
from Kino_search import main

import Kino_search
from core.keyboards.reply import keyboard_start, keyboard_film_choice_film_func, keyboard_film_choice_date_func, keyboard_sec_choice_sec_func, keyboard_sec_choice_date_func
from print_from_db import Print_res


previous_messages = {}



async def get_start(message: Message):
    # await bot.send_message(message.from_user.id, f'Hello {message.from_user.first_name}')
    res = Print_res.info()
    res_text = f'Данный бот собирает информацию с официальных сайтов кинотеатров о предстоящих сеансах и выдаёт эту информацию пользователю. ' \
               f'\nДанные собираются со следующих кинотеатров:\n ' \
               f'{res}\n'\
               f'\n"Какие фильмы вообще есть?" - выдаёт уникальные названия фильмов, показывая не более 3 самых дешёвых сеансов\n' \
               f'\n"Конкретный фильм" - выдаёт все сеансы выбранного фильма в выбранные даты\n' \
               f'\n"Конкретный ТЦ" - выдаёт все сеансы выбранного ТЦ в выбранный день\n'
    await message.answer(f'Приветствую, <b>{message.from_user.first_name}</b>!\n'
                         f'{res_text}', parse_mode="html")
    await get_update(message)


async def start_menu(message: Message):
    await message.answer(f'Вернуться в начало - это всё равно будущее', reply_markup=keyboard_start)

async def get_update(message: Message):#, bot: Bot):
    res = Print_res.need_wait()
    await message.answer(f'Идёт обновление данных...\n{res}')
    Kino_search.main()
    await message.answer(f'Данные обновлены', reply_markup=keyboard_start)


async def get_res_from_unique(message: Message):#, bot: Bot):
    res = Print_res.print_unique()
    await message.answer(f'{res}', reply_markup=keyboard_start, parse_mode="html")


async def get_film_from_film(message: Message):#, bot: Bot):
    keyboard = keyboard_film_choice_film_func()
    await message.answer(f'Выберите фильм', reply_markup=keyboard)
async def get_date_from_film(message: Message):#, bot: Bot):
    keyboard = keyboard_film_choice_date_func(message.text)
    previous_messages[message.from_user.id] = message.text
    await message.answer(f'Выберите дату', reply_markup=keyboard)
async def get_res_from_film(message: Message):#, bot: Bot):
    res = Print_res.print_film(previous_messages[message.from_user.id], message.text)
    await message.answer(f'{res}', reply_markup=keyboard_start, parse_mode="html")


async def get_sec_from_sec(message: Message):#, bot: Bot):
    keyboard = keyboard_sec_choice_sec_func()
    await message.answer(f'Выберите ТЦ', reply_markup=keyboard)
async def get_date_from_sec(message: Message):#, bot: Bot):
    keyboard = keyboard_sec_choice_date_func(message.text)
    previous_messages[message.from_user.id] = message.text
    await message.answer(f'Выберите дату', reply_markup=keyboard)
async def get_res_from_sec(message: Message):#, bot: Bot):
    res = Print_res.print_sec(previous_messages[message.from_user.id], message.text)
    await message.answer(f'{res}', reply_markup=keyboard_start, parse_mode="html")


async def get_info_bot(message: Message):#, bot: Bot):
    res = Print_res.info()
    res_text = f'Данный бот собирает информацию с официальных сайтов кинотеатров о предстоящих сеансах и выдаёт эту информацию пользователю. '\
               f'\nДанные собираются со следующих кинотеатров:\n '\
               f'{res}\n'\
               f'\n"Какие фильмы вообще есть?" - выдаёт уникальные названия фильмов, показывая не более 3 самых дешёвых сеансов\n' \
               f'\n"Конкретный фильм" - выдаёт все сеансы выбранного фильма в выбранные даты\n' \
               f'\n"Конкретный ТЦ" - выдаёт все сеансы выбранного ТЦ в выбранный день\n'
    await message.answer(f'{res_text}', reply_markup=keyboard_start, parse_mode="html")
