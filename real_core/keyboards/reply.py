import asyncio
from aiogram import types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup
from aiogram import Bot, Dispatcher, types

state_text = ['Приёмы пищи',
              'Календарь',
              'Продукты',
              'Инструкция']

keyboard_restart = ReplyKeyboardMarkup(keyboard=[
    [
        KeyboardButton(text='Главное меню')
    ]
], resize_keyboard=True, input_field_placeholder='/start')#, is_persistent=True)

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
], resize_keyboard=True)#, is_persistent=True)



state_text_inline = ['Главное меню', 'Закончить', 'Заново заполнить приём пищи']
async def keyboard_new_eating_inline():
    buttons = [
        [
            types.InlineKeyboardButton(text='Главное меню', callback_data='Главное меню inline')
        ],
        [
            types.InlineKeyboardButton(text='Заново заполнить приём пищи', callback_data='Заново заполнить приём пищи inline new')
        ],
        [
            types.InlineKeyboardButton(text='Закончить', callback_data='Закончить inline')
        ]
    ]
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard

async def keyboard_new_eating_edit_inline():
    buttons = [
        [
            types.InlineKeyboardButton(text='Главное меню', callback_data='Главное меню inline')
        ],
        [
            types.InlineKeyboardButton(text='Заново заполнить приём пищи', callback_data='Заново заполнить приём пищи inline edit')
        ],
        [
            types.InlineKeyboardButton(text='Закончить', callback_data='Закончить inline')
        ]
    ]
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard




async def keyboard_eating_today_func(nums_in_day):

    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ],
        [
            KeyboardButton(text='Добавить приём пищи')
        ]
    ]
    for num_eating in nums_in_day:
        keyboard.append([KeyboardButton(text=f'{num_eating} приём пищи')])
    keyboard_eating_today = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')#, one_time_keyboard=True)
    return keyboard_eating_today


async def keyboard_new_eating_func():
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ],
        [
            KeyboardButton(text='Закончить')
        ],
        [
            KeyboardButton(text='Заново заполнить приём пищи')
            # KeyboardButton(text='Заново')
        ]
    ]

    keyboard_new_eating = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='Б Ж У М')#, is_persistent=False)
    return keyboard_new_eating



async def keyboard_edit_eating_func():
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ],
        [
            KeyboardButton(text='Добавить продукт в этот приём пищи')
        ],
        [
            KeyboardButton(text='Заново заполнить приём пищи')
        ],
        [
            KeyboardButton(text='Удалить приём пищи')
        ]
    ]
    keyboard_edit_eating = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='Б Ж У М', one_time_keyboard=True)
    return keyboard_edit_eating


async def keyboard_calendar_func(dates):
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ]
    ]
    for date in dates:
        keyboard.append([KeyboardButton(text=str(date))])
    keyboard_calendar = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')#, is_persistent=True)
    return keyboard_calendar

async def keyboard_calendar_days_in_month(dates):
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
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
    keyboard_calendar = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')
    return keyboard_calendar


async def keyboard_day_of_calendar_func():
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ],
        [
            KeyboardButton(text='Редактировать')
        ]
    ]
    keyboard_calendar = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')#, is_persistent=True)
    return keyboard_calendar




async def keyboard_get_time_zone():
    keyboard = [
        [
            KeyboardButton(text='-12'),
            KeyboardButton(text='-11'),
            KeyboardButton(text='-10'),
            KeyboardButton(text='-9'),
            KeyboardButton(text='-8'),
            KeyboardButton(text='-7')
        ],
        [
            KeyboardButton(text='-6'),
            KeyboardButton(text='-5'),
            KeyboardButton(text='-4'),
            KeyboardButton(text='-3'),
            KeyboardButton(text='-2'),
            KeyboardButton(text='-1')
        ],
        [
            KeyboardButton(text='0'),
            KeyboardButton(text='+1'),
            KeyboardButton(text='+2'),
            KeyboardButton(text='+3'),
            KeyboardButton(text='+4'),
            KeyboardButton(text='+5')
        ],
        [
            KeyboardButton(text='+6'),
            KeyboardButton(text='+7'),
            KeyboardButton(text='+8'),
            KeyboardButton(text='+9'),
            KeyboardButton(text='+10'),
            KeyboardButton(text='+11')
        ],
        [
            KeyboardButton(text='+12'),
            KeyboardButton(text='+13'),
            KeyboardButton(text='+14')
        ]
    ]
    keyboard_zone = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')
    return keyboard_zone


async def keyboard_get_time_delta():
    keyboard = [
        [
            KeyboardButton(text='00:00'),
            KeyboardButton(text='01:00'),
            KeyboardButton(text='02:00'),
            KeyboardButton(text='03:00')
        ],
        [
            KeyboardButton(text='04:00'),
            KeyboardButton(text='05:00'),
            KeyboardButton(text='06:00'),
            KeyboardButton(text='07:00')
        ],
        [
            KeyboardButton(text='08:00'),
            KeyboardButton(text='09:00'),
            KeyboardButton(text='10:00'),
            KeyboardButton(text='11:00')
        ],
        [
            KeyboardButton(text='12:00'),
            KeyboardButton(text='13:00'),
            KeyboardButton(text='14:00'),
            KeyboardButton(text='15:00')
        ],
        [
            KeyboardButton(text='16:00'),
            KeyboardButton(text='17:00'),
            KeyboardButton(text='18:00'),
            KeyboardButton(text='19:00')
        ],
        [
            KeyboardButton(text='20:00'),
            KeyboardButton(text='21:00'),
            KeyboardButton(text='22:00'),
            KeyboardButton(text='23:00')
        ],
    ]
    keyboard_zone = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')
    return keyboard_zone


async def keyboard_notification():
    keyboard = [
        [
            KeyboardButton(text='00:00'),
            KeyboardButton(text='01:00'),
            KeyboardButton(text='02:00'),
            KeyboardButton(text='03:00')
        ],
        [
            KeyboardButton(text='04:00'),
            KeyboardButton(text='05:00'),
            KeyboardButton(text='06:00'),
            KeyboardButton(text='07:00')
        ],
        [
            KeyboardButton(text='08:00'),
            KeyboardButton(text='09:00'),
            KeyboardButton(text='10:00'),
            KeyboardButton(text='11:00')
        ],
        [
            KeyboardButton(text='12:00'),
            KeyboardButton(text='13:00'),
            KeyboardButton(text='14:00'),
            KeyboardButton(text='15:00')
        ],
        [
            KeyboardButton(text='16:00'),
            KeyboardButton(text='17:00'),
            KeyboardButton(text='18:00'),
            KeyboardButton(text='19:00')
        ],
        [
            KeyboardButton(text='20:00'),
            KeyboardButton(text='21:00'),
            KeyboardButton(text='22:00'),
            KeyboardButton(text='23:00')
        ],
        [
            KeyboardButton(text='Не присылать уведомления')
        ]
    ]
    keyboard_notif = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')
    return keyboard_notif

async def keyboard_about_payments():
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ],
        [
            KeyboardButton(text='Создать платёж')
        ]
    ]
    keyboard_payments = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='')
    return keyboard_payments


async def keyboard_pay(link_for_pay):
    buttons = [
        [
            types.InlineKeyboardButton(text='Оплатить', url=link_for_pay)
        ],
        [
            types.InlineKeyboardButton(text='Главное меню', callback_data='Главное меню inline')
        ]
    ]
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=buttons)
    return keyboard



async def keyboard_my_products():
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ],
        [
            KeyboardButton(text='Добавить продукт')
        ],
        [
            KeyboardButton(text='Удалить продукт')
        ]
    ]
    keyboard_products = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')#, is_persistent=True)
    return keyboard_products


async def keyboard_my_products_empty():
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ],
        [
            KeyboardButton(text='Добавить продукт')
        ]
    ]
    keyboard_products = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')#, is_persistent=True)
    return keyboard_products

async def keyboard_my_products_del(products: str):
    keyboard = [
        [
            KeyboardButton(text='Главное меню')
        ]
    ]
    products = products.split('\n')
    for num_eating in products:
        keyboard.append([KeyboardButton(text=num_eating)])
    keyboard_products = ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True, input_field_placeholder='/start')#, one_time_keyboard=True)
    return keyboard_products