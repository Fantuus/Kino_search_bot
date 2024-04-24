from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from print_from_db import Print_res

state_text = ['Приём пищи',
              'Календарь',
              'Поиск',
              'Инструкция']

keyboard_start = ReplyKeyboardMarkup(keyboard=[
    [
        KeyboardButton(text=state_text[0]),
        KeyboardButton(text=state_text[1])
    ],
    [
        KeyboardButton(text=state_text[2])
    ],
    [
        KeyboardButton(text=state_text[3])
    ]
], resize_keyboard=True, input_field_placeholder='/start')

def keyboard_eating_today_func(num_in_day):

    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ],
        [
            KeyboardButton(text='Добавить приём пищи')
        ]
    ]
    for num_eating in range(1, num_in_day+1):
        keyboard.append([KeyboardButton(text=f'{num_eating} приём пищи')])
    keyboard_eating_today = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')
    return keyboard_eating_today


def keyboard_new_eating_func():
    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ],
        [
            KeyboardButton(text='Закончить')
        ],
        [
            KeyboardButton(text='Заново')
        ]
    ]
    keyboard_new_eating = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='Б Ж У М')
    return keyboard_new_eating



def keyboard_edit_eating_func():
    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ],
        [
            KeyboardButton(text='Добавить продукт в этот приём пищи')
        ],
        [
            KeyboardButton(text='Заново заполнить приём пищи')
        ]
    ]
    keyboard_edit_eating = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=False,
                                                    input_field_placeholder='Б Ж У М')
    return keyboard_edit_eating


def keyboard_calendar_func(dates):
    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ]
    ]
    for date in dates:
        keyboard.append([KeyboardButton(text=str(date))])
    keyboard_calendar = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='/start')
    return keyboard_calendar

def keyboard_calendar_days_in_month(dates):
    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ]
    ]
    iterat = 0
    sub = 5
    vrem = []
    for date in dates:
        if iterat == sub:
            keyboard.append(vrem.copy())
            vrem = []
            iterat = 0
        iterat += 1
        vrem.append(KeyboardButton(text=str(date)))
        # keyboard.append([KeyboardButton(text=str(date))])
    if iterat != 0:
        keyboard.append(vrem.copy())
    keyboard_calendar = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='/start')
    return keyboard_calendar


def keyboard_day_of_calendar_func():
    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ],
        [
            KeyboardButton(text='Показать что я ел')
        ],
        [
            KeyboardButton(text='Редактировать')
        ]
    ]
    keyboard_calendar = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, one_time_keyboard=True, input_field_placeholder='/start')
    return keyboard_calendar


def keyboard_from_day_calendar_select_eating_func():
    keyboard = [
        [
            KeyboardButton(text='Вернуться в начало')
        ],
        [
            KeyboardButton(text='1 приём пищи')
        ],
        [
            KeyboardButton(text='2 приём пищи')
        ],
        [
            KeyboardButton(text='3 приём пищи')
        ]
    ]
    keyboard_from_day_calendar_select_eating = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')
    return keyboard_from_day_calendar_select_eating
