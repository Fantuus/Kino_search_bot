from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from print_from_db import Print_res


keyboard_start = ReplyKeyboardMarkup(keyboard=[
    [
        KeyboardButton(text='Обновить данные о сеансах')
    ],
    [
        KeyboardButton(text='Какие фильмы вообще есть?')
    ],
    [
        KeyboardButton(text='Конкретный фильм')
    ],
    [
        KeyboardButton(text='Конкретный ТЦ')
    ],
    [
        KeyboardButton(text='О боте')
    ]
], resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='Только /start и кнопки')


def keyboard_film_choice_film_func():
    res = Print_res.print_unique_film_for_film()
    keyboard = [[KeyboardButton(text='Вернуться в начало')]]
    for name_film in res:
        keyboard.append([KeyboardButton(text=name_film)])
    keyboard_film_choice_film = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='Только /start и кнопки')
    return keyboard_film_choice_film


def keyboard_film_choice_date_func(name_film):
    res = Print_res.possible_date_for_film(name_film)
    print(res)
    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ],
        [
            KeyboardButton(text='Все даты')
        ]
    ]
    for date in res:
        keyboard.append([KeyboardButton(text=date)])
    keyboard_film_choice_date = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='Только /start и кнопки')
    return keyboard_film_choice_date






def keyboard_sec_choice_sec_func():
    res = Print_res.print_unique_sec_for_sec()
    keyboard = [[KeyboardButton(text='Вернуться в начало')]]
    for sec in res:
        keyboard.append([KeyboardButton(text=sec)])
    keyboard_sec_choice_sec = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='Только /start и кнопки')
    return keyboard_sec_choice_sec



def keyboard_sec_choice_date_func(cinema):
    res = Print_res.possible_date_for_sec(cinema)
    keyboard = [[KeyboardButton(text='Вернуться в начало')]]
    for date in res:
        keyboard.append([KeyboardButton(text=date)])
    keyboard_sec_choice_date = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='Только /start и кнопки')
    return keyboard_sec_choice_date
